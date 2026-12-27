"""Altitude Sickness Calculator - educational risk estimator, not medical advice."""

def risk(altitude_m, ascent_m_per_day, sleeping_altitude_m=None, prior_ams=False):
    sleeping=sleeping_altitude_m if sleeping_altitude_m is not None else altitude_m
    score=0; reasons=[]
    if altitude_m>=2500: score+=2; reasons.append("above 2500 m")
    if altitude_m>=3500: score+=2; reasons.append("above 3500 m")
    if altitude_m>=4500: score+=3; reasons.append("above 4500 m")
    if sleeping>3000 and ascent_m_per_day>500:
        score+=3; reasons.append("sleeping-altitude gain over 500 m/day above 3000 m")
    elif ascent_m_per_day>300 and sleeping>2500:
        score+=1; reasons.append("fast ascent")
    if prior_ams: score+=2; reasons.append("previous altitude sickness")
    level="low" if score<=2 else "moderate" if score<=5 else "high" if score<=8 else "very high"
    return {"score":score,"level":level,"reasons":reasons}

def acclimatisation_plan(start_m, target_m):
    plan=[]; alt=start_m; day=1
    while alt<target_m:
        gain=500 if alt>=3000 else 800
        alt=min(target_m,alt+gain); plan.append((day,alt,"rest day" if day%3==0 and alt<target_m else "ascend"))
        day+=1
        if day>30: break
    return plan

def hydration_litres(altitude_m, trek_hours=6):
    return round(2.5 + max(0,altitude_m-2500)/2000 + trek_hours*0.15,1)

def main():
    print("Altitude Sickness Calculator Demo (educational only, not medical advice)")
    for alt,ascent in [(2200,400),(3500,600),(4500,700),(5364,500)]:
        r=risk(alt,ascent)
        print(f"  {alt} m, +{ascent} m/day -> risk {r['level']} (score {r['score']}); {'; '.join(r['reasons']) or 'no major flags'}")
    print("\nSample acclimatisation from 1400 m to 4500 m:")
    for day,alt,note in acclimatisation_plan(1400,4500):
        print(f"  Day {day}: sleep at {alt} m ({note})")
    print(f"Hydration guide at 4500 m: ~{hydration_litres(4500)} litres/day")

if __name__=="__main__": main()
