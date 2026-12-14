"""Metro Card Recharge Optimizer - cheapest way to pay for metro rides."""
from dataclasses import dataclass

@dataclass
class Pack:
    name: str; price: float; rides: int  # rides=0 means unlimited-ish balance pack handled below
    validity_days: int

def cost_pay_per_ride(fare, rides): return fare*rides

def best_plan(fare, rides_per_week, weeks=4):
    total_rides=rides_per_week*weeks
    options=[]
    options.append(("Pay per ride", cost_pay_per_ride(fare,total_rides), total_rides))
    packs=[Pack("10-ride pack (10% off)", fare*10*0.90,10,30),Pack("20-ride pack (15% off)", fare*20*0.85,20,45),Pack("50-ride pack (25% off)", fare*50*0.75,50,60),Pack("Monthly pass", 1800, 999,30)]
    for p in packs:
        if p.rides>=900:
            cost=p.price*weeks/4 if weeks>4 else p.price
            # monthly pass only sensible if it beats pay-per-ride
            options.append((p.name, round(cost,2), total_rides))
        else:
            packs_needed=-(-total_rides//p.rides)  # ceil
            leftover=packs_needed*p.rides-total_rides
            options.append((f"{p.name} x{packs_needed} ({leftover} rides spare)", round(packs_needed*p.price,2), packs_needed*p.rides))
    return total_rides, sorted(options,key=lambda x:x[1])

def main():
    print("=== Metro Card Recharge Optimizer ===")
    for fare,rpw,label in [(40,10,"Daily commuter (Delhi-style)"),(30,4,"Occasional rider"),(50,14,"Heavy user, 2 trips/day")]:
        total,opts=best_plan(fare,rpw)
        print(f"\n{label}: fare Rs{fare}, {rpw} rides/week -> {total} rides/month")
        for name,cost,_ in opts: print(f"  {name:<38} Rs{cost:,.0f}  (Rs{cost/total:.1f}/ride)")
        best=opts[0]; base=[o for o in opts if o[0]=="Pay per ride"][0]
        print(f"  >> Best: {best[0]} saves Rs{base[1]-best[1]:,.0f}/month vs pay-per-ride")
        if best[1]>base[1]: print("  >> Actually pay-per-ride is cheapest here.")

if __name__=="__main__": main()
