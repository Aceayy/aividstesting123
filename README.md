# 2D cartoon Shorts (Pillow + NumPy + FFmpeg)

Everything needed to make the "What if..." 2D cartoon Shorts, so the work can run from any computer or a cloud box.
No keys are stored here.

## Folders

| path | what |
|---|---|
| `original/never-turned-in/` | first cartoon: `cartoon.py` (drawing helpers, scenes), `sync.py` (voice sync), `music.py` (Sneak Mode mix), Liam narration |
| `original/group-project/` | second cartoon (best approved example): `short.py`, `choices.py` (synth music), `score.py`, Liam narration |
| `original/group-project/choices/` | approved music previews: `2 - Sneak Mode.wav` (mischievous/deadpan), `4 - Extra Life.wav` (fast/chaotic) |
| `original/CLAUDE_2D_VIDEO_HANDOFF.md` | full description of the method, style and checks |
| `original/AGENTS.md` | owner's publishing rules (no keys inside) |
| `kit/kit.py` | shared kit: helpers + actor from short.py, camera cuts, extra cast (Leo, Mom), props, Sneak Mode / Extra Life synth for any length, `render()` with the centered blurred Reel border |
| `kit/sets.py` | reusable sets: bedroom, classroom, desk, calendar, clock, counter badge, title pop |
| `kit/fonts/` | free look-alike fonts (Anton for Impact, Comic Neue for Comic Sans, Liberation Sans for Arial). On Windows the real fonts in C:/Windows/Fonts are used first |
| `episodes/<ep>/` | each new episode: `script.txt` (exact narration text with tags) and `Liam.mp3` (the one ElevenLabs take). Episode code and finished videos go here too |
| `finished/` | finished videos |

## The five new episodes (narration already generated, one take each)

1. `ep1_start_early`  - "I'll start the project early" (counter: days left)
2. `ep2_group_chat`   - four friends can't pick food, 3 AM (counter: clock / poll votes)
3. `ep3_one_percent`  - phone at 1% (counter: battery)
4. `ep4_pop_quiz`     - five stages of panic (counter: stage 1-5)
5. `ep5_fake_sick`    - fake sick day (counter: thermometer)

Voice: ElevenLabs "Liam - Energetic, Social Media Creator" (TX3LPaxmHKxFdv7VOQHJ), eleven_v4, sped up 1.15x at mix time.

## Requirements

Python 3 with Pillow and NumPy, plus ffmpeg and ffprobe on the PATH.

```
pip install pillow numpy
```

## House style (short)

- Vertical 1080x1920, 24 fps, logical 540x960 canvas with K=2.
- Bright colours, thick dark outlines, characters always moving (arms, gaze, blinks, reactions).
- No shot over 2.2 s; `kit.render()` refuses to render if one is longer.
- A changing counter on screen from second 0, the premise caption in the first 2 s, a close moving first frame.
- Music: Sneak Mode or Extra Life (synthesized, no ElevenLabs music), ducked under the punchline.
- Every export: final mp4 with the centered blurred border (foreground 864x1536 at overlay=(W-w)/2:(H-h)/2), plus a video-only file, an audio file, and narration/music stems.
- No romance. No "send this to your friend".

## Finished episodes (in `finished/<ep>/`: final mp4, video only, mix audio, voice only, music only)

| # | episode | length | music |
|---|---|---|---|
| 1 | What If You Started the Project Early | 22.1 s | Sneak Mode |
| 2 | What If Four Friends Picked a Place to Eat | 22.4 s | Extra Life |
| 3 | What If Your Phone Hit 1 Percent | 19.0 s | Extra Life |
| 4 | What If Your Teacher Said Pop Quiz | 25.9 s | Sneak Mode |
| 5 | What If You Faked Being Sick | 20.3 s | Sneak Mode |
| 6 | What If You Rested Your Eyes for 5 Minutes | 18.0 s | Sneak Mode |
| 7 | What If You Opened Chips Quietly in Class | 17.6 s | Sneak Mode |
| 8 | What If You Said Just One More Episode | 18.1 s | Sneak Mode |
| 9 | What If Your Mom Said We Have Food at Home | 15.8 s | Sneak Mode |
| 10 | What If You Said Five Minutes Away | 18.5 s | Extra Life |
| 11 | What If You Said Im Not Even Tired at a Sleepover | 20.9 s | Sneak Mode |
| 12 | What If Your Mom Said Just One More Thing | 16.5 s | Sneak Mode |
| 13 | What If You Waved Back at Someone | 14.3 s | Sneak Mode |
| 14 | What If Your Best Friend Was Absent for Find a Partner | 16.2 s | Sneak Mode |
| 15 | What If You Snuck a Snack at 2 AM | 15.9 s | Sneak Mode |
| 16 | What If You Took a Group Photo with Friends | 15.8 s | Extra Life |
| 17 | What If You Said I Know a Shortcut | 13.0 s | Extra Life |
| 18 | What If You Tried to Open a Pickle Jar | 14.5 s | Extra Life |
| 19 | What If You Said You Too to the Waiter | 15.3 s | Sneak Mode |
| 20 | What If You Hit Snooze on Your Alarm | 15.5 s | Sneak Mode |
| 21 | What If Your Teacher Said Ill Wait | 15.5 s | Sneak Mode |
| 22 | What If Your Mom Said Ill Just Be Five Minutes | 12.8 s | Extra Life |
| 23 | What If the Teacher Called on You and You Werent Listening | 14.1 s | Sneak Mode |
| 24 | What If You Texted the Family Group Chat by Mistake | 15.6 s | Sneak Mode |
| 25 | What If You Made a Cool Entrance on the First Day | 12.0 s | Extra Life |
| 26 | What If There Was One Slice of Pizza Left | 14.4 s | Sneak Mode |
| 27 | What If Your Little Brother Borrowed Your Phone | 15.3 s | Extra Life |
| 28 | What If You Got the Giggles During a Silent Test | 17.1 s | Sneak Mode |
| 29 | What If You Stepped on a LEGO at Night | 16.0 s | Extra Life |
| 30 | What If You Saw Your Teacher at the Grocery Store | 16.2 s | Sneak Mode |
| 31 | What If You Carried All the Groceries in One Trip | 14.9 s | Extra Life |
| 32 | What If the Wi-Fi Went Out for Five Minutes | 16.8 s | Sneak Mode |
| 33 | What If Your Charger Was Just Out of Reach | 15.8 s | Extra Life |
| 34 | What If You Said Goodbye Then Walked the Same Way | 15.9 s | Sneak Mode |
| 35 | What If Your Family Said Were Leaving at a Party | 17.2 s | Extra Life |
| 36 | What If You Tried to Take a Picture of the Moon | 14.3 s | Sneak Mode |
| 37 | What If You Forgot Why You Walked Into a Room | 14.9 s | Extra Life |
| 38 | What If You Got Hiccups During a Presentation | 15.7 s | Sneak Mode |
| 39 | What If You Tried to Cut Your Own Bangs | 14.6 s | Extra Life |
| 40 | What If You Had to Fold a Fitted Sheet | 14.8 s | Extra Life |
| 41 | What If Your Little Brother Copied Everything You Said | 16.9 s | Sneak Mode |
| 42 | What If Your Stomach Growled During a Silent Test | 17.3 s | Sneak Mode |
| 43 | What If You Ate Ice Cream Way Too Fast | 17.9 s | Extra Life |
| 44 | What If Your Sweater Got Stuck on Your Head | 14.9 s | Sneak Mode |
| 45 | What If You Had to Blow Up All the Balloons | 16.2 s | Extra Life |
| 46 | What If You Had to Find the End of the Tape | 14.9 s | Sneak Mode |
| 47 | What If Your Phone Fell on Your Face in Bed | 14.4 s | Extra Life |
| 48 | What If You Had to Plug In a USB | 13.1 s | Sneak Mode |
| 49 | What If You Walked Barefoot on Hot Sand | 14.1 s | Extra Life |
| 50 | What If Your Family Tried to Take One Good Photo | 15.0 s | Sneak Mode |
| 51 | What If You Got a Paper Cut | 10.6 s | Extra Life |
| 52 | What If You Ate a Huge Lunch Before Math Class | 14.4 s | Sneak Mode |
| 53 | What If You Opened a Present in Front of Everyone | 15.0 s | Extra Life |
| 54 | What If You Had to Carry a Full Glass of Water | 14.9 s | Sneak Mode |
| 55 | What If Your Sneeze Disappeared | 14.8 s | Extra Life |
| 56 | What If You Had to Wait for Your Pizza to Cool | 14.7 s | Sneak Mode |
| 57 | What If Your Little Brother Found the Bubble Wrap | 12.8 s | Extra Life |
| 58 | What If You Had to Remember a Phone Number | 13.5 s | Sneak Mode |
| 59 | What If Your Shoelace Came Untied in a Race | 13.7 s | Extra Life |
| 60 | What If You Lost the TV Remote | 12.5 s | Sneak Mode |
| 61 | What If the Ketchup Wouldn't Come Out | 12.7 s | Extra Life |
| 62 | What If Your Foot Fell Asleep | 13.0 s | Sneak Mode |
| 63 | What If the Vending Machine Ate Your Money | 12.3 s | Extra Life |
| 64 | What If You Got Brain Freeze | 12.1 s | Sneak Mode |
| 65 | What If the Wifi Went Out During Your Game | 13.5 s | Extra Life |
| 66 | What If You Held the Door for Someone Way Too Far Away | 13.0 s | Sneak Mode |
| 67 | What If Your Pen Ran Out of Ink During a Test | 13.2 s | Extra Life |
| 68 | What If Your Sock Slid Off Inside Your Shoe | 13.5 s | Sneak Mode |
| 69 | What If You Sat on a Wet Bench | 13.0 s | Extra Life |
| 70 | What If Your Earbuds Got Tangled | 13.3 s | Sneak Mode |
| 71 | What If You Had to Spell a Word Out Loud in Class | 15.4 s | Extra Life |
| 72 | What If Your Nose Itched While Your Hands Were Full | 14.3 s | Sneak Mode |
| 73 | What If a Song Got Stuck in Your Head | 13.7 s | Extra Life |
| 74 | What If You Called Your Teacher Mom | 11.6 s | Sneak Mode |
| 75 | What If You Thought There Was One More Stair | 13.2 s | Extra Life |
| 76 | What If You Forgot Your Locker Combination | 13.0 s | Sneak Mode |
| 77 | What If You Wore Your Shirt Inside Out All Day | 14.3 s | Extra Life |
| 78 | What If You Had to Stay Awake on a Long Car Ride | 13.8 s | Sneak Mode |
| 79 | What If Your Straw Kept Floating Up | 13.8 s | Extra Life |
| 80 | What If Your Alarm Went Off in Class | 15.2 s | Sneak Mode |
| 81 | What If You Tried to Peel a Sticker Off in One Piece | 16.8 s | Extra Life |
| 82 | What If You Had to Get the Last Bit of Toothpaste Out | 13.6 s | Sneak Mode |
| 83 | What If Your Mom Called You by Every Name but Yours | 14.6 s | Extra Life |
| 84 | What If You Had to Sleep the Night Before a Big Trip | 19.0 s | Sneak Mode |
| 85 | What If Your Hand Got Stuck in a Chip Can | 15.0 s | Extra Life |
| 86 | What If Your Pillow Got Too Warm at Night | 18.0 s | Sneak Mode |
| 87 | What If You Went to an All You Can Eat Buffet | 16.0 s | Extra Life |
| 88 | What If You Dropped Your Phone in the Car Seat Gap | 17.0 s | Sneak Mode |
| 89 | What If a Fly Got Into Your Room | 15.0 s | Extra Life |
| 90 | What If You Had to Open a Toy in Plastic Packaging | 15.1 s | Sneak Mode |
| 91 | What If You Waited in Line for the Best Ride | 18.4 s | Extra Life |
| 92 | What If Your Hoodie String Got Pulled Out | 17.3 s | Sneak Mode |
| 93 | What If You Had to Catch a Bus That Was Already Leaving | 15.5 s | Extra Life |
| 94 | What If the Automatic Door Didn't Open for You | 15.9 s | Sneak Mode |
| 95 | What If Your Ice Cream Started Melting Down the Cone | 15.5 s | Extra Life |
| 96 | What If You Stepped in a Puddle with Socks On | 16.8 s | Sneak Mode |
| 97 | What If You Opened the Fridge Looking for a Snack | 17.9 s | Extra Life |
| 98 | What If You Stepped on Gum with Your New Shoes | 18.5 s | Sneak Mode |
| 99 | What If You Said No to Wearing a Jacket | 17.4 s | Extra Life |
| 100 | What If You Lost Your Phone While Holding It | 16.7 s | Sneak Mode |
| 101 | What If Your Mom Said Clean Your Room in Five Minutes | 17.3 s | Extra Life |
| 102 | What If You Had a Staring Contest with Your Little Brother | 18.3 s | Sneak Mode |
| 103 | What If Your Dog Actually Ate Your Homework | 16.5 s | Extra Life |
| 104 | What If You Found the Perfect Hide and Seek Spot | 18.2 s | Sneak Mode |
| 105 | What If Your Ball Got Stuck in a Tree | 17.1 s | Extra Life |
| 106 | What If You Tried to Make Toast by Yourself | 17.4 s | Sneak Mode |
| 107 | What If You Showed the Class a Magic Trick | 17.3 s | Extra Life |
| 108 | What If Your Cat Sat on Your Keyboard | 17.3 s | Sneak Mode |
| 109 | What If You Tried to Stop the Microwave Before It Beeps | 16.9 s | Extra Life |
| 110 | What If You Pretended to Be Asleep to Get Carried Inside | 18.5 s | Sneak Mode |
| 111 | What If Your Birthday Candles Wouldn't Go Out | 14.4 s | Extra Life |

Make one: `cd episodes/<ep> && python episode.py test` (contact sheet) then `python episode.py` (full render, about 15-30 s), then `tools/finish.sh <ep>`.

## Voice pending (in `no_voice/<ep>/`: video only, music-only mp4, music, script; see no_voice/README.md)

| # | episode | length (est.) | music |
|---|---|---|---|
| 112 | What If a Mosquito Got in Your Room at Night | 16.8 s | Sneak Mode |
| 113 | What If a Little Kid Pressed Every Button in the Elevator | 17.5 s | Extra Life |
| 114 | What If Your Umbrella Flipped Inside Out | 17.5 s | Sneak Mode |
| 115 | What If You Spilled Juice on Your Shirt on Picture Day | 19.5 s | Extra Life |
| 116 | What If Your Friends Said the Pool Was Warm | 16.4 s | Sneak Mode |
| 117 | What If the Dentist Asked You Questions with His Hands in Your Mouth | 17.2 s | Extra Life |
| 118 | What If Every Step You Took Made the Floor Creak | 16.8 s | Sneak Mode |
| 119 | What If You Asked for Just a Little Off the Top | 16.8 s | Extra Life |
| 120 | What If You Had to Use the Bathroom in the Middle of a Movie | 18.7 s | Sneak Mode |
| 121 | What If Your Bubble Gum Bubble Got Way Too Big | 16.5 s | Extra Life |
| 122 | What If You Forgot to Mute in Online Class | 16.9 s | Sneak Mode |
| 123 | What If You Found Money in Your Old Jeans | 16.4 s | Extra Life |
| 124 | What If You Tried to Sleep In on a Saturday | 17.0 s | Sneak Mode |
| 125 | What If You Played the Claw Machine One More Time | 17.3 s | Extra Life |
| 126 | What If You Walked Off with the Wrong Cart at the Store | 17.8 s | Sneak Mode |
| 127 | What If Your Eraser Ripped a Hole in Your Homework | 17.3 s | Extra Life |
| 128 | What If You Got Stuck Behind Slow Walkers in the Hallway | 17.3 s | Sneak Mode |
| 129 | What If You Tried to Swing All the Way Around | 17.0 s | Extra Life |
| 130 | What If You Had to Carry a Full Lunch Tray Across the Cafeteria | 16.8 s | Sneak Mode |
| 131 | What If You Raised Your Hand and Then Forgot the Answer | 16.2 s | Extra Life |
| 132 | What If You Tried to Sneak a Cookie Before Dinner | 15.4 s | Sneak Mode |
| 133 | What If You Had to Wake Your Dad Up from His Nap | 16.8 s | Extra Life |
| 134 | What If You Got a Splinter and Your Mom Found Out | 16.4 s | Sneak Mode |
| 135 | What If Your Pencil Kept Breaking in the Sharpener | 14.3 s | Extra Life |
| 136 | What If You Pushed a Door That Said Pull | 14.4 s | Sneak Mode |
| 137 | What If You Tried to Ride Your Bike with No Hands | 15.7 s | Extra Life |
| 138 | What If You Had to Get a Bad Test Signed by Your Mom | 15.0 s | Sneak Mode |
| 139 | What If There Was a Spider on Your Ceiling at Bedtime | 15.5 s | Extra Life |
| 140 | What If You Raced Your Little Brother to the Front Seat | 15.7 s | Sneak Mode |
| 141 | What If It Snowed All Night but School Wasn't Canceled | 14.7 s | Extra Life |
| 142 | What If Your Sock Had a Hole at a Friend's House | 15.3 s | Sneak Mode |
| 143 | What If Your Little Brother Yelled the Floor Is Lava | 16.4 s | Extra Life |
| 144 | What If You Fell Asleep on the Bus Ride Home | 14.6 s | Sneak Mode |
| 145 | What If You Threw a Paper Airplane in Class | 14.3 s | Extra Life |
| 146 | What If Your Little Brother Shook Your Soda | 15.2 s | Sneak Mode |
| 147 | What If You Got Stuck Halfway Across the Monkey Bars | 14.3 s | Extra Life |
| 148 | What If You Tried to Learn How to Whistle | 14.5 s | Sneak Mode |
| 149 | What If You Built a Sandcastle Right by the Water | 14.9 s | Extra Life |
| 150 | What If Your Jacket Zipper Got Stuck | 16.3 s | Sneak Mode |
| 151 | What If You Were the Last One Left in Dodgeball | 15.2 s | Extra Life |
| 152 | What If Your Loose Tooth Finally Came Out at Lunch | 14.9 s | Sneak Mode |
| 153 | What If You Tried to Stay Up Until Midnight on New Year's Eve | 13.5 s | Extra Life |
| 154 | What If You Ate the Sourest Candy in the World | 13.0 s | Sneak Mode |
| 155 | What If Your Cousin Double Bounced You on the Trampoline | 13.8 s | Extra Life |
| 156 | What If You Had to Get a Shot at the Doctor | 13.9 s | Sneak Mode |
| 157 | What If You Flew a Kite on the Windiest Day of the Year | 13.2 s | Extra Life |
| 158 | What If You Couldn't Stop Laughing in the Library | 13.3 s | Sneak Mode |
| 159 | What If You Built the Biggest Pillow Fort Ever | 13.0 s | Extra Life |
| 160 | What If You Forgot Your Song at the Piano Recital | 12.6 s | Sneak Mode |
| 161 | What If You Went Down the Tallest Water Slide in the Park | 12.9 s | Extra Life |
| 162 | What If You Poured a Giant Bowl of Cereal and There Was No Milk | 14.5 s | Sneak Mode |
| 163 | What If You Caught Your Very First Fish | 12.3 s | Extra Life |
