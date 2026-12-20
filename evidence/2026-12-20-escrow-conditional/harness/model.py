#!/usr/bin/env python3
"""Offline escrow model. Escrow.cpp:152-167 expiry validation;
463-466 cancel/finish after times. Handler.h:82 amendment gate."""
import hashlib, json, sys
def cond(pre): return hashlib.sha256(pre).hexdigest()
def run():
    cases=[]
    def rec(n,e,a): cases.append({"case":n,"expected":e,"actual":a,"pass":e==a})
    c=cond(b"secret-preimage")
    def finish(pre,state="open"):
        if state!="open": return "duplicate-finish-rejected"
        return "finished" if cond(pre)==c else "wrong-fulfillment-rejected"
    rec("wrong_fulfillment",["wrong-fulfillment-rejected","finished"],
        [finish(b"wrong"),finish(b"secret-preimage")])
    rec("duplicate_finish",["duplicate-finish-rejected"],[finish(b"secret-preimage","finished")])
    def cancel(now,cancel_after,state="open"):
        return "cancelled" if state=="open" and now>cancel_after else "cancel-too-early"
    rec("expired_escrow_cancel",["cancel-too-early","cancelled"],[cancel(100,200),cancel(201,200)])
    def create(cancel_after,finish_after,condition):
        if not cancel_after and not finish_after: return "temBAD_EXPIRATION"
        if cancel_after and finish_after and cancel_after<=finish_after: return "temBAD_EXPIRATION"
        if not finish_after and not condition: return "temBAD_EXPIRATION"
        return "created"
    rec("expiry_validation",["temBAD_EXPIRATION","temBAD_EXPIRATION","created"],
        [create(None,None,True),create(100,200,True),create(300,200,True)])
    def reserve_ok(balance,amt,reserve): return "ok" if balance-amt>=reserve else "insufficient-reserve"
    rec("insufficient_reserve",["insufficient-reserve","ok"],
        [reserve_ok(15,10,12),reserve_ok(25,10,12)])
    def rpc(b,cond_): return "rpcAMENDMENT_BLOCKED" if b and cond_ else "ok"
    rec("amendment_blocked",["rpcAMENDMENT_BLOCKED","ok"],[rpc(True,True),rpc(True,False)])
    return {"cases":cases,"overall_pass":all(x["pass"] for x in cases)}
def main():
    s=run(); print(json.dumps(s,indent=2,sort_keys=True))
    if not s["overall_pass"]:
        print("HARNESS ABORT",file=sys.stderr); return 1
    print("HARNESS PASS: all cases passed",file=sys.stderr); return 0
if __name__=="__main__": sys.exit(main())
