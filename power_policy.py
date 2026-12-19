import json,sys,math
GUARDS=("manual_hold","interactive_session","jobs_running","backup_running","inhibitor_active","lid_open_unlocked")
def decide(observation,now,idle_since=None):
    if not isinstance(observation,dict) or type(now) not in (int,float) or not math.isfinite(now):raise ValueError("invalid input")
    at=observation.get("at")
    if type(at) not in (int,float) or not math.isfinite(at) or not 0<=now-at<=60:return {"status":"HOLD_UNKNOWN","idle_since":None}
    if any(type(observation.get(k)) is not bool for k in GUARDS) or type(observation.get("idle")) is not bool:return {"status":"HOLD_UNKNOWN","idle_since":None}
    if any(observation[k] for k in GUARDS) or not observation["idle"]:return {"status":"HOLD_BUSY","idle_since":None}
    if type(idle_since) not in (int,float) or not math.isfinite(idle_since) or idle_since>at or idle_since<0:idle_since=now
    # Caller must reset continuity if any sampling gap exceeds the freshness bound.
    if observation.get("continuous") is not True:idle_since=now
    if now-idle_since<1800:return {"status":"OBSERVE_IDLE","idle_since":idle_since}
    if observation.get("wake_qualified") is not True:return {"status":"HOLD_WAKE_UNQUALIFIED","idle_since":idle_since}
    return {"status":"READY_FOR_REVIEW","idle_since":idle_since,"suspend_authorized":False}
if __name__=="__main__":
    with open(sys.argv[1]) as f:print(json.dumps(decide(**json.load(f)),indent=2))
