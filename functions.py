
#if the current amount is greater than the total, then something else is going wrong. 
#there can't be more than the current total amount of progressive characters available in the manual. 
def amount_squad(needed, current_amount, total, max_slots: int = 12):
    
    return int(max_slots *current_amount/total) >= needed if current_amount <=total else None