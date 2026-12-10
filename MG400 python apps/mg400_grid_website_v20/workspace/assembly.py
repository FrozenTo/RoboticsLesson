from .grid import target
from .store import config,sequences,save,SEQUENCES
from robot import motion,tools
from robot.tasks import tasks

def transfer_plan(source,dest):
    if source==dest: raise ValueError('Select different source and destination cells')
    a=target(source,'pick_z'); b=target(dest,'place_z')
    return pick_plan(a)+place_plan(b)

def pick_plan(t):
    return [(f"Above {t['name']}",lambda:motion.above(t)),('Lower to pickup',lambda:motion.lower(dict(t,press=False),kind='pick')),('Suction on',lambda:(tools.suction(True),tasks.pause(config['pick_settle_seconds']))),('Lift part',motion.lift)]

def place_plan(t):
    return [(f"Above {t['name']}",lambda:motion.above(t)),('Lower to placement',lambda:motion.lower(t)),('Release and blow',lambda:(tools.suction(False),tasks.pause(config['place_settle_seconds']),tools.blow())),('Return to safe Z',motion.lift)]

def plan_action(kind,name):
    if kind=='above':
        t=target(name); return [(f'Above {name}',lambda:motion.above(t))]
    if kind=='pick': return pick_plan(target(name,'pick_z'))
    if kind=='place': return place_plan(target(name,'place_z'))
    raise ValueError('Unknown action')

def run_plan(plan):
    for i,(_,fn) in enumerate(plan): tasks.step(i+1); fn(); tasks.check()

def start_plan(label,builder):
    # task lock and store lock protect validation from concurrent edits
    from .store import lock
    with lock:
        plan=builder()
        return tasks.start(label,[x[0] for x in plan],lambda:lambda:run_plan(plan))

def sequence_plan(steps):
    if not steps or len(steps)>50: raise ValueError('Sequence needs 1–50 transfers')
    plan=[]
    for step in steps: plan.extend(transfer_plan(step['source'],step['destination']))
    return plan

def save_sequence(name,steps):
    name=name.strip()[:80]
    if not name: raise ValueError('Sequence name required')
    sequence_plan(steps)
    new=dict(sequences); new[name]=steps; save(SEQUENCES,new); sequences.update(new)
