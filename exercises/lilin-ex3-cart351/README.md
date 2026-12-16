# queries
## three
- find entries using $or, showing entries where the after_mood is positive. goes through each one with after_mood: happy, neutral, calm, serene, well
- no sort needed
- returns results and then moods array that are positive

## four
- selects all entries, so find it empty because we want it all and need no specification
- sorts event_name using default 1
- returns results and then events with event_name array

## five
- finds entries using $or, showing entries where the days are only monday or tuesday
- sorts the entries with by event_affect_strength, no specific requirement so uses default 1
- returns results and then days array

## six
- starts find with $and, because there are two $or requirements to be met. first one checks all the entries with start_mood that are negative. then after_mood does the same. The negative moods are sad, angry, neutral, calm, anxious, moody and hurt.
- sorts it with weather using default 1
- returns results and then weather array