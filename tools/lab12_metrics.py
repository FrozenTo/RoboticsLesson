"""Offline Lab 1/2 analysis. Reads CSV only; no robot, serial or network access."""
import argparse
import csv
import json
import math
from collections import defaultdict
from statistics import mean, median, stdev


def number(value):
    n = float(value)
    if not math.isfinite(n):
        raise ValueError(f"Non-finite measurement: {value!r}")
    return n


def rows(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        data = list(csv.DictReader(f))
    if not data:
        raise ValueError(f"{path}: no measurement rows (empty template)")
    return data


def group(data, *fields):
    result = defaultdict(list)
    for r in data:
        result[tuple(r[k] for k in fields)].append(r)
    return result


def series(data, field='t_ms'):
    if len(data) < 2:
        raise ValueError('At least two samples required')
    ts = [number(r[field]) for r in data]
    dt = [b-a for a, b in zip(ts, ts[1:])]
    if min(dt) <= 0:
        raise ValueError('Timestamps must be strictly increasing; split reboots/wraps')
    return ts, dt


def summary(values):
    return dict(n=len(values), mean=mean(values), maximum=max(values),
                minimum=min(values), sample_std=stdev(values) if len(values)>1 else None) if values else None


def sequence_gaps(data):
    seq = [int(r['seq']) for r in data]
    steps = [b-a for a, b in zip(seq, seq[1:])]
    if any(d <= 0 for d in steps):
        raise ValueError('Sequence resets or duplicates; split captures')
    return sum(d-1 for d in steps)


def timing(data):
    out = []
    for (trial, config), records in group(data, 'trial_id', 'config').items():
        ts, dt = series(records)
        n = len(records)
        gaps = sequence_gaps(records)
        hz = 1000*(n-1)/(ts[-1]-ts[0])
        span = (ts[-1]-ts[0]+median(dt))/1000
        out.append(dict(trial_id=trial, config=config, samples=n, elapsed_estimate_s=span,
                        observed_hz=hz, median_interval_ms=median(dt),
                        interval_ms=summary(dt), missing_sequence_numbers=gaps,
                        meets_10s_count=995 <= n <= 1005,
                        timing_consistent_with_100hz=9 <= median(dt) <= 11 and gaps==0 and max(dt)<=11 and min(dt)>=9))
    return out


def window(data, start, end):
    a,b = number(start), number(end)
    if b <= a:
        raise ValueError('Window end must be after start')
    selected = [r for r in data if a <= number(r['t_ms']) < b]
    series(selected)
    return selected


def pressures(data):
    if any(r['cal_ok'] != '1' for r in data):
        raise ValueError('Pressure calibration invalid')
    if sequence_gaps(data):
        raise ValueError('Sequence gap in selected window')
    _, dt = series(data)
    if min(dt)<9 or max(dt)>11:
        raise ValueError('Pulse window is not a continuous nominal 100 Hz recording')
    return [number(r['p_gauge_kpa']) for r in data]


def pulse(data, windows):
    captures = group(data, 'trial_id', 'config')
    output = []
    seen = set()
    for w in windows:
        trial = w['trial_id']
        if trial in seen:
            raise ValueError(f'Duplicate pulse window: {trial}')
        seen.add(trial)
        if number(w['baseline_end_ms']) > number(w['plateau_start_ms']):
            raise ValueError(f'Overlapping or reversed windows: {trial}')
        paired = {}
        for config in ('raw', 'opamp'):
            records = captures.get((trial, config), [])
            b = window(records, w['baseline_start_ms'], w['baseline_end_ms'])
            p = window(records, w['plateau_start_ms'], w['plateau_end_ms'])
            bval,pval = pressures(b),pressures(p)
            signal = abs(mean(pval)-mean(bval))
            noise = stdev(pval)
            snr = 20*math.log10(signal/noise) if signal>0 and noise>0 else None
            paired[config] = ([(r['seq'],r['t_ms']) for r in b],
                              [(r['seq'],r['t_ms']) for r in p],
                              dict(baseline_kpa=mean(bval),plateau_kpa=mean(pval),
                                   amplitude_kpa=signal,noise_std_kpa=noise,snr_db=snr))
        if paired['raw'][:2] != paired['opamp'][:2]:
            raise ValueError(f'{trial}: windows not paired by device timestamp and sequence')
        output.append(dict(trial_id=trial, raw=paired['raw'][2], opamp=paired['opamp'][2]))
    stats = {c:summary([r[c]['snr_db'] for r in output if r[c]['snr_db'] is not None]) for c in ('raw','opamp')}
    differences = [r['opamp']['snr_db']-r['raw']['snr_db'] for r in output
                   if r['opamp']['snr_db'] is not None and r['raw']['snr_db'] is not None]
    return dict(paired_trials=len(output), defined_snr_pairs=len(differences),
                at_least_30_defined_pairs=len(differences)>=30, per_trial=output,
                snr_db=stats, paired_snr_change_db=summary(differences),
                note='Undefined SNR for zero signal/noise is null, never infinity or zero.')


def resolution(data, windows):
    captures = group(data, 'trial_id', 'config')
    levels = defaultdict(list)
    seen = set()
    for w in windows:
        key=(w['trial_id'],w['config'])
        if key in seen:
            raise ValueError(f'Duplicate resolution trial: {key}')
        seen.add(key)
        if w['reference_kind'] not in ('measured','model'):
            raise ValueError('Reference kind must be measured or model, not firmware-derived pressure')
        if abs(number(w['end_ms'])-number(w['start_ms'])-5000)>1:
            raise ValueError('Use manually selected five-second stable windows')
        selected = window(captures.get(key,[]),w['start_ms'],w['end_ms'])
        ts, dt = series(selected)
        if ts[0]-number(w['start_ms'])>220 or number(w['end_ms'])-ts[-1]>220 or min(dt)<180 or max(dt)>220:
            raise ValueError(f'{key}: stable window is not a continuous 5 Hz recording')
        adc = [number(r['adc']) for r in selected]
        if any(n<0 or n>4095 or n!=int(n) for n in adc):
            raise ValueError(f'{key}: invalid ADC counts')
        levels[(w['config'],w['reference_kind'],number(w['compression_ml']))].append(
            (mean(adc),stdev(adc),number(w['reference_kpa'])))
    output=[]
    for config,kind in sorted({k[:2] for k in levels}):
        results=[]
        for (c,k,level), trials in sorted(levels.items()):
            if (c,k)!=(config,kind):
                continue
            means=[t[0] for t in trials]
            results.append(dict(compression_ml=level,repetitions=len(trials),adc_mean=mean(means),
                                repeat_std_adc=stdev(means) if len(means)>1 else None,
                                mean_within_window_std_adc=mean(t[1] for t in trials),
                                reference_kpa=mean(t[2] for t in trials)))
        x=[r['adc_mean'] for r in results]; y=[r['reference_kpa'] for r in results]
        sx=sum((a-mean(x))**2 for a in x)
        sy=sum((b-mean(y))**2 for b in y)
        if len(x)<3 or sx==0 or sy==0:
            raise ValueError(f'{config}: need three distinct reference points')
        slope=sum((a-mean(x))*(b-mean(y)) for a,b in zip(x,y))/sx
        offset=mean(y)-slope*mean(x)
        r2=1-sum((b-slope*a-offset)**2 for a,b in zip(x,y))/sy
        for r in results:
            std=r['repeat_std_adc']
            r['practical_resolution_kpa_1sigma']=abs(slope)*std if std is not None else None
        output.append(dict(config=config,reference_kind=kind,kpa_per_adc=slope,offset_kpa=offset,r_squared=r2,
                           protocol_complete={r['compression_ml'] for r in results}=={2,5,8} and all(r['repetitions']==10 for r in results),
                           levels=results,note='Model reference gives an estimate, not independent absolute accuracy.'))
    return output


def pump(data):
    ts,dt=series(data)
    states=[int(r['pump']) for r in data]
    if any(s not in (0,1) for s in states):
        raise ValueError('Pump column must be actual measured 0/1 state')
    p=[number(r['p_kpa']) for r in data]
    switches=[i for i in range(1,len(states)) if states[i]!=states[i-1]]
    on=[p[i] for i in switches if states[i]==1]
    off=[p[i] for i in switches if states[i]==0]
    durations={0:[],1:[]}
    for a,b in zip(switches,switches[1:]):
        durations[states[a]].append((ts[b]-ts[a])/1000)
    elapsed=(ts[-1]-ts[0])/1000
    return dict(elapsed_s=elapsed,starts=len(on),starts_per_min=len(on)*60/elapsed,
                on_pressure_kpa=summary(on),off_pressure_kpa=summary(off),
                complete_on_s=summary(durations[1]),complete_off_s=summary(durations[0]),
                duty_percent=100*sum(s*d for s,d in zip(states,dt))/sum(dt),
                note='Switch pressure/time resolution is limited by sampling; first and last partial cycles excluded from complete durations.')


def latency(data):
    host=[]; atom=[]
    for r in data:
        a,b=number(r['station_received_ms']),number(r['robot_command_sent_ms'])
        if b<a:
            raise ValueError('Station command precedes receipt')
        host.append(b-a)
        if r['clock_basis']=='common':
            sent=number(r['atom_sent_ms'])
            if sent>a:
                raise ValueError('Atom send is later than station receipt; check clock alignment')
            atom.append(a-sent)
        elif r['clock_basis']!='station_only':
            raise ValueError('clock_basis must be common or station_only')
    return dict(station_to_command_ms=summary(host),atom_to_station_ms=summary(atom),
                total_button_trials=len(data),common_clock_trials=len(atom))


def remote(data):
    output=[]
    for (poll,mode), records in group(data,'poll_interval_s','camera_mode').items():
        vals=[]
        for r in records:
            if r['result'] not in ('success','failed','refused'):
                raise ValueError('Unknown job outcome')
            if r['result']=='success':
                a,b,f=number(r['send_frame']),number(r['motion_frame']),number(r['video_fps'])
                if a<0 or b<a or f<=0:
                    raise ValueError('Invalid video frame measurement')
                vals.append(1000*(b-a)/f)
        if number(poll)<=0:
            raise ValueError('Invalid polling interval')
        output.append(dict(poll_interval_s=number(poll),camera_mode=mode,attempts=len(records),
                           successful=len(vals),failed_or_refused=len(records)-len(vals),
                           motion_latency_ms=summary(vals),nominal_polls_per_hour=3600/number(poll)))
    return output


def refit(data, rounds=5, glasses_per_round=4):
    if rounds < 1 or glasses_per_round < 1:
        raise ValueError('Round and glass counts must be positive')
    planned = rounds * glasses_per_round
    fields=('picked_from_input','placed_on_workstation','picked_from_workstation','placed_in_output')
    pairs=set(); passed=failed=incomplete=0
    for r in data:
        key=(int(r['round']),int(r['glass_id']))
        if key in pairs or not (1<=key[0]<=rounds and 1<=key[1]<=glasses_per_round):
            raise ValueError('Duplicate or invalid round/glass pair')
        pairs.add(key)
        s=[r[k].strip().lower() for k in fields]
        if any(x not in ('yes','no','n/a','') for x in s):
            raise ValueError('Use yes/no/n/a; blank means not recorded')
        if all(x=='yes' for x in s): passed+=1
        elif 'no' in s: failed+=1
        else: incomplete+=1
    return dict(planned=planned,passed=passed,failed=failed,unrecorded_or_incomplete=planned-passed-failed,
                complete=passed+failed==planned,observed_success_percent=100*passed/(passed+failed) if passed+failed else None)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=('timing','pulse','resolution','pump','latency','remote','refit'))
    p.add_argument('csv'); p.add_argument('--windows')
    p.add_argument('--rounds', type=int, default=5, help='Refit round count')
    p.add_argument('--glasses-per-round', type=int, default=4, help='Refit glass count per round')
    a=p.parse_args()
    functions={'timing':timing,'pulse':pulse,'resolution':resolution,'pump':pump,
               'latency':latency,'remote':remote,'refit':refit}
    try:
        args=[rows(a.csv)]
        if a.mode in ('pulse','resolution'):
            if not a.windows: raise ValueError('--windows is required')
            args.append(rows(a.windows))
        if a.mode == 'refit':
            args.extend([a.rounds, a.glasses_per_round])
        print(json.dumps(functions[a.mode](*args),indent=2,allow_nan=False))
    except (ValueError,KeyError,TypeError,OSError) as exc:
        p.exit(2,f'Measurement validation failed: {exc}\n')


if __name__=='__main__':
    main()
