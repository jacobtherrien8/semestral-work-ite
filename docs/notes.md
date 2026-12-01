# Hockey Stick Recommender – Specification

## Purpose
The program recommends a hockey stick (length, flex, kick point and curve) based on the player's age, height, weight, position and playing style.

## Inputs
| Input | Allowed values |
|---|---|
| Age | 10–99 years |
| Height | 100–210 cm |
| Weight unit | 1 = kg, 2 = lbs |
| Weight | 20–150 kg (checked after conversion to kg) |
| Position | forward, defense |
| Style | sniper, playmaker, power |
| Length preference | short, normal, long |
| Flex preference | soft, normal, stiff |

Spaces and capital letters are ignored in text answers.
If an answer is not valid, an error message is shown and the question is asked again.
Typing `e` at any question stops the program with the message "Hockey recommendation stopped."

## Outputs
| Output | Values |
|---|---|
| Length | whole cm, and inches (1 decimal) |
| Flex | 30–150, multiple of 5 |
| Kick point | low, mid, high |
| Curve | toe, mid, heel |

## Rules

### Weight conversion
If the weight is given in lbs: weight (kg) = weight (lbs) * 0.453592

### Length
length = 0.81 * height (cm) + adjustment

| Position | short | normal | long | Rounding |
|---|---|---|---|---|
| forward | -0.5 cm | 0 cm | +1 cm | down |
| defense | 0 cm | +1 cm | +2 cm | up |

Forwards round down (shorter stick, better puck control). Defensemen round up (longer reach).
Length in inches = length (cm) / 2.54, rounded to 1 decimal.

### Flex
raw flex = 1.1 * weight (kg), which is half of the weight in lbs.
The raw flex is rounded to a multiple of 5:
- stiff: rounded up
- soft: rounded down
- normal: rounded to the nearest multiple of 5 (exactly halfway rounds up)

The result is limited to 30 minimum and 150 maximum.

### Kick point and curve
| Style | Kick point | Curve |
|---|---|---|
| sniper | low | toe |
| playmaker | mid | mid |
| power | high | heel |

A low kick point gives a quick release, a high kick point gives more power on slapshots.

## Worked example
Input: 25 years, 180 cm, 80 kg, forward, sniper, normal length, normal flex
- Length: 0.81 * 180 + 0 = 145.8, rounded down = 145 cm (57.1 in)
- Flex: 1.1 * 80 = 88, nearest multiple of 5 = 90
- Kick point: low
- Curve: toe

## Limits
- The 0.81 length factor and the length adjustments are approximations based on common sizing advice, not an official formula.
- Flex values above about 110 are rare in stores.
- Age is only an entry condition (minimum 10). It does not change the recommendation.