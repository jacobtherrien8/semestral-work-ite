
"""
Convert lbs to kg :     1 lbs = 0.453592 kg
Weight(float) type by the player
Unit(string) : kg or lbs
"""

LBS_TO_KG = 0.453592

def convert_lbs_to_kg(weight, unit):

    if unit == 'lbs':
        return weight*LBS_TO_KG

    return weight


"""
Returns (float) the weight in kg
"""
    