# Answers from the book, for the S questions Zac left blank or said were already in the book
Compiled 2026-12-23 by continuity-reader for fiction-director, after the full read of The Patience of the Dark (Prologue to Epilogue, sections 1 to 7b).

How this was built. Every quote below is copied from the section findings files (sec1 to sec7b), which quote the chapter files in `numbered\` and were checked against the page by the readers. Chapter and paragraph numbers are the `numbered\ch_NN.txt` numbers (Ch 99 is the Epilogue). Where a finding says the page is silent, the searches are named. For a few blanks no reader logged anything (S135, S137, S138, S140, S141, S149, S150), so this compile ran its own greps over `numbered\ch_*.txt` and names them. Packet chapter labels run early or late in places (Ch 48 items sit in Ch 52 and Ch 53, Ch 45 items in Ch 47); the chapter given here is the file that holds the line.

Scope. The 92 blank questions in `blank_questions.txt`, plus the ones Zac answered with "read the book" or the like (S4, S7, S9, S16 to S19, S33 to S36, S39, S42, S49, S73, S98, S104, S108 to S110, S113, S114, S132), plus S6, S15, S40 and S133 where the page bears on his answer. The voice tables S54 to S69 and the sub-rows S164 to S169 have blank cells too; S54 to S69 get one grouped entry, and the S164 to S169 rows are answered chapter by chapter inside the section findings files, not repeated here.

Status words. AGREES means the page matches Zac's answer. CONTRADICTS means a line on the page goes against his answer, with the quote. SILENT means the page does not say, with the searches. SETTLED ELSEWHERE means another Zac answer already covers it. AUTHOR CHOICE means the page gives facts but the question is his call (those are carried to `author_choices.md` where they belong there).

Grouping follows the sheet's section headings (Section 3 story, Section 4 characters, Section 5 speech by person, Section 6 region speech, Section 7 world-building, Section 8 Book 2, then S152 to S163, then Section 10 pitches). The S ranges under each heading are matched by number order against the sheet's heading list, since the packet does not print the headings; the S152 to S163 group is left untitled because its sheet heading was not confirmed.

---

## Section 3. Story-level questions and the major beats

### S4. Dain with the horses in Ch 21 (Zac "Where did you get he was outside with the horse from?")
CONTRADICTS, one line. Ch 21 P56, Ash speaking, "“Garr’s in position. Dain’s outside the walls with the horses, staging our exit. Aurelia’s with him, but she’s already tethered to Weslin; that link’s steady."" It is the only line in the book that puts Dain with the horses (grep "with the horses", Ch 21 P56 and Ch 32 P212, which is Neavin and the Stormhaven horses). The rest of the page backs Zac. Ch 21 P21 "He turned then, gesturing to Dain. “You’re dismissed. Prep what you need. We move tonight.”", Ch 21 P23 "“Neavin, Dain, and I step back now.", and Ch 23 P79 "“We’re leaving as the delegation Harmon and Neavin used on their way in. They left under the first distraction. You’re filling the numbers.”" Inside, Ch 22 P142 to P144, "At the far end of the hall stood a man in a prison guard’s uniform" then "“Dain?!”", his only Ch 22 lines, as Zac said. Fix Ch 21 P56 and restate Aurelia's place (Ch 23 P131 has her riding in with Garr).

### S6 and S15. Who knew Adin is a Ringbearer
MIXED (CONTRADICTS at Ch 53 P88 and P89). Ch 20 is where the brothers hear it, but by another name. Ch 20 P140 "Jasper, a ring bearing" and P144 "“Adin has the Stone now.”" The page never says Jasper is Adin (grep "Jasper", Ch 20 P140 only), so the reader cannot yet join the two, though Zac's answer has the brothers knowing. Ch 53 P90 "“Adin is a Ringbearer,” Harmon said" is the reveal to the room, which fits Zac (only Harmon and the brothers knew). Two lines in Ch 53 go against him. Ch 53 P89 "The company drew breath as one. Even the brothers went still." plays the brothers as surprised. Ch 53 P88 "He raised his right hand. The ring on it was the twin of Harmon's." is the line Zac said was never canon and breaks the magic system; it is on the page (only "twin of" for a ring in the book). Both are Must or Should fix in sec7b.

### S7. Ch 25, Weslin relays a Harmon message (Zac "So I changed it")
CONTRADICTS in the file that was read. Ch 25 P106 still reads "When the voice of young Weslin appeared in his head, Weslin relayed the message from Harmon. The message was sharp and to the point. ‘What can you tell me about the fort? Are the defenders alive? Anyone left in the city? Can you get word to them?’" and P108 "“He wants us to send them a message, let them know we're out here.”" Zac is right that Harmon is up at the end of Ch 23 (Ch 23 P128 "“Not today,” Harmon said through gritted teeth.", P142 he rides out). But the relay is Day 6 after nightfall, and Ch 27 the same day has "“Luca’s team hasn’t heard back from us in nearly a day. They’ve sent three messages.”" (P16) and "He’s been out most of the day. Drifting in and out." (P158). Ch 30 P43 to P45 already reads the Ch 25 relay as Weslin alone ("Looks like I was talking to just Weslin there. Harmon was out of action."). The file read was `Edited folder_`; if Zac's change is in a newer copy, the director should find it.

### S9. Luca walking away is told, not shown (Zac "No it is shown")
AGREES. Ch 40 P176 "Luca released her hand, looking to the heavens, and slowly rose. The wind tugged at his cloak. He turned, gaze empty." then P178 "“I did.”" The leaving is the rise and the turn. Ch 50 confirms he is gone, P37 his sleeping place "empty save for a single bracelet lying in the dust ... Broken." and P98 "Somewhere out there, Luca walked alone". The shard matches Zac too, Ch 40 P136 "He reached for the shard and pulled. Every ounce. All of it.", P159 to P160 "Crack. / The sound of a goblet hitting a stone floor.", P168 to P169 "The onyx shard was gone. / Only black dust remained." The Shadow Realm is never named (grep, every chapter, none).

### S16. Harvest Moon ceremony and the seventh bell deadline, same event?
AGREES on the main point, two different things. The Harvest Moon is the false prophet clue, Ch 35 P296 "papers referencing a list of converts and purification dates. All pointed to a ceremony scheduled under the Harvest Moon. A name was signed beneath it: "High Minister Varin of the New Flame."" and P297 Aldrek "“That title doesn’t exist. It’s a fabrication.”" The seventh bell is the hanging of the governor's family, Ch 45 P191 "“Seventh bell. Grand courtyard. Red banners. Gallows already built.”", and it strikes in Ch 48 P276 "Then the bell struck, seventh bell, first chime". The page never joins them (grep "Harvest Moon", Ch 35 only). One wording for the director. Zac wrote "That is a fly that is old, so it already happened." Read as "the seventh bell already happened", nothing on the page fits (every "seventh" hit is the same rescue night, Ch 45, Ch 48, Ch 49 P8, Ch 52 P40). Read as "an old flyer", it fits the Harvest Moon papers, a past event. The book needs no change either way; the corrections list line "it already happened" should be checked against his meaning.

### S17. The rooftop watchers (Zac "you need to find context clues")
AGREES. Ch 32 P106 "On a tall tenement across the way, the shadow of a figure in dark robes leaned out, watching. Then, just as quickly, it was gone." The clues for Torn are on the page. He left the prison in a borrowed magistrate's robe (Ch 23 P61), rode off alone (Ch 27 P139 "already on one of the horses, racing away from the camp"), and in Ch 46 says "I have been following you since I saw you at your camp" (P18) and "Every setback since the prison? That was me. The missteps, the near-misses, you weren’t cursed, Harmon. You were hunted." (P72). Ch 38 P79 "“Two done.”", P81 "“One to go.”", P82 "He watched the Queen from above", and the page never ties him to Adin (grep "Adin" Ch 38, none). Ch 49 P77 "“Three. Gone.”" and Mirelle's note P85 "“This time, no names. Only instructions,”" fit Zac's hired assassin. Ch 24 P113 "Two crossed out" makes the Ch 24 watcher read as the same man as Ch 38; Zac did not rule Ch 24, and the page agrees with that reading.

### S18. Who sent the arrow message and the Pass team (Zac "Luca did ... boots on ground")
MOSTLY AGREES, one fix. Ch 26 P31 to P34 Lysana writes and fires it with Luca beside her, "She fired it. Her arrow flew true and struck the church’s doorframe." Ch 30 P194 "You’re the ones from the arrow's message?" Ch 31 the poison plan is the team's own. The only line against Zac is the Ch 25 relay above, P108 "“He wants us to send them a message, let them know we're out here.”", which puts the idea in Harmon's mouth. Ch 30 P222 "And Harmon sent me." refers to the whole Pass mission split off at Rellisford, not the arrow.

### S19. The treaty in Ch 32 (Zac "I only said it like four times")
AGREES, with one name for Zac to confirm. Ch 4 P8 "The pact re-signing only came around once a decade, and it rotated between the kingdoms with a stake in it. Ten years ago, it had been held in Aldoria". Ch 24 P1 "the bells of the fifth night of the Accord Renewal" and P2 "It was the fifth day of the Ten-Day Accord Festival". Ch 18 P56 "now that the new treaty has been signed in Opindale between Opindale, Aldoria, and Moradaer". Ch 34 P45 Madrelis "With the treaty signed, there’s talk that the war games may resume." The third member is Moradaer on the page every time (Ch 5 P1, Ch 18 P56, Ch 24 P2); the packet header says Morlin, and Zac's own words were "the Opindale, Adoria, and Moreland, or the other one". Morlin is the occupying power on the page (Ch 33 P97 "That’s Morlin for you."). Carried to author_choices. The Stormhaven Armistice is a different, older paper, Ch 47 P33 "One even signed the Stormhaven Armistice from that throne." (only use).

---

## Section 4. Character questions

### S33. Dain's surname and covers (Zac "A Kerswell")
AGREES except one word. Ch 11 P102 "“Right. Lord Alric Rendsdale of House Emberlight, cousin to the Wraithmoors,” Dain recited." Ch 12 P44 "“Lord Alric Rendsdale of House Emberlight from Estmere." Ch 32 P214 to P215 "Lord Theren Vayle, a minor lord who deals in horses". CONTRADICTS once, Ch 10 P61 "You are a noble from Reldwyn." (only "Reldwyn" in the book); change to Estmere. Ch 35 P163 the tailor's "“You’ve come from House Vanneth, yes?" reads as a con, the tailor mistaking them for another house, so it can stand unless Zac meant Vanneth to become Vayle.

### S34. Riven in the Forgehallow cover (Zac "Family firend")
CONTRADICTS in Ch 11. Ch 11 P103 "“A cousin you once trained with is locked up." and P105 "“Riven’s your old friend." Two covers in one briefing. Ch 12 P20, the one the Warden hears, fits Zac, "He is a man of... particular importance to the family I represent." Ch 10 P61 also gives "Riven is a political prisoner or a diplomatic asset, your choice." Make Ch 11 say family friend.

### S35. Riven and Nyssa, and the "brother" line
CONTRADICTS on the brother line, AGREES on the feeling. Zac said there is no Dain line calling Riven her brother. He is right that Ch 48 has none, but the line is on the page in Ch 52 (the packet's "Ch 48" items sit in Ch 52), said by Dain, P20 "“I’ve got Nyssa and her brother Riven searching the city itself.”", P22 "“Nyssa’s brother,” Dain said, matter-of-fact.", P45 "“he’s Nyssa’s brother. Grew up alongside her in the same orphanage. Not blood, but he calls her sister, and she calls him the same.”" Nyssa says it first, Ch 23 P46 "“This is my brother,” she said smoothly. “Riven.”" and Ch 27 P127 "Not blood, but close as it gets." "Riven always wanted more" is plain, Ch 41 P26 "“I’ve been falling for you since we were barely old enough to swing a dagger. Every stupid, dangerous year after that just made it worse.”" and P49 Nyssa "“I do love you, Riven,” she said. “Maybe not the way you want. But I do.”" The Ch 23 hug, P43 "Her arms wrapped around him with an urgency that betrayed more than friendship". One small point, no line has Riven call her sister (grep, Ch 52 P45 only), so P45 is Dain's read.

### S36. Aymir and Taerel, half-brothers (Zac "Yes")
AGREES in most places, CONTRADICTS in three. Ch 7 P122 "“No. Same father, different mothers. Dad raised them both." Ch 25 P32 "“When our father helped hide a few of his tribe, his mother was among them." Ch 50 P132 "“I’m only two years older than you,” Aymir said." Against Zac, Ch 50 gives one mother to both, P108 "“Home is west,” he said. “Mother’s garden, Father’s workbench." and P136 "“Parents will be glad to see us,” Aymir said quietly. “Mother will pretend she isn’t counting the days."; "Dad" for Father in Ch 26 P69 "“tell Dad I tried.”" and Ch 50 P150 "“We should schedule time to go see Dad,”"; and Ch 3 P64 Luca "“You do know they are not really brothers, right?”", which can read as a jab. Home town, Ch 31 P75 "A city called Varneth."

### S39. Torrek's look and the collar (Zac "Reau wears the collar ... both can be true")
Look AGREES (both stand). Ch 23 P49 "He was massive, arms corded with muscle and old scars.", Ch 28 P43 "Torrek had the look of a boulder chipped from the mountains", Ch 27 P64 "a pale, wiry man". Collar CONTRADICTS in Ch 23. Ch 23 P49 "A wide iron collar ringed his throat, runes flickering faintly along its edge." is on Torrek, and Calen (Reau) in the same cell has none (P66 to P75). Reau's collar is on the page from Ch 28 P77 "Silver-laced collar, full binding rune. Been wearing it ever since." and Ch 33 P93 "It’s a binding collar. Suppresses power." It comes off in Ch 51 P57.

### S40. Keryn's age (Zac "17")
CONTRADICTS. The only age line for her, Ch 42 P101 "He leaned slightly toward Reau and murmured, “She’s no older than Weslin’s age.”" Weslin is fourteen (Ch 19 P103), so the reader fixes her at fourteen or under. Ch 42 P94 "She was young" is fine. Her name also never reaches Riven before the narration uses it (Ch 42 P102, first use).

### S42. Aldrek's clothes and title (Zac "You know the answer to this, A is right")
Title AGREES. Ch 7 P130 "“I am. A former knight, I was a breaker of men. ... So I left Sir Thorne behind and became Brother Aldrek Thorne.”" Clothes CONTRADICT in places. Ch 18 P46 "layered ivory and gray" against Ch 18 P137, the same morning, "robed in deep burgundy trimmed with silver". White robes in Ch 44 P188 "his white robes flaring" and Ch 45 P24, P48, P60. Armor under the robes is not stated in Ch 7.

### S49. Ash's mother's broken charm (Zac "I never wrote that")
AGREES, the page has no charm for Ash. Grep "charm" (case-insensitive) hits 12 chapters, each hit read in its paragraph. Objects are only Ch 10 P49 (a hearth "rotating charm that turned the logs"), Ch 13 P121 ("a small charm Taerel had given him long ago", a carved wooden token) and Ch 51 P48 (Riven, "Figured it was a ward or some old charm."). The rest are the word for manner, Ch 2 P3, Ch 7 P15 (Adin's "effortless charm"), Ch 10 P61, Ch 14 P78, Ch 17 P70 and P87, Ch 18 P71, Ch 23 P8, Ch 32 P67, Ch 37 P162, Ch 41 P159. None is Ash's or broken. The charm lives only in the old Guide.

### S52. Speaker Albrecht (Zac "public knowledge")
AGREES. Ch 35 P237 Vellith "“The Speaker’s methods are sometimes... elegant.”" P238 Dain "“You mean Speaker Albrecht?”" Dain names him first, which fits a public name. Only uses (grep), Ch 35.

---

## Section 5. Speech and accent lock, by person

### S54 to S69. The blank cells in the voice tables (accent method, lock yes or no)
SETTLED ELSEWHERE for the method. Zac's general answers cover the blank "accent method" cells, phonetic spelling is back (S95, S96, corrections list), contractions go back where a speaker uses them (S74), and lower-class speakers slip (S94 for Riven). The blank "lock my recommendation" cells are his to tick; the page shows how far each voice is from his words today. Neavin is standard spelling almost everywhere, with the real voice in Ch 32 P58 "Ain't just fanatics ... Somebody's been training 'em." and Ch 34 P182 "Looks solid 'til it ain't." Garr's Texas shows once, Ch 19 P35 "Y'all are burning rope we don't have." Ash's dock voice shows a little, Ch 53 P56 "most of 'em never even knew by what". Riven's Aldorian slip is on no page (sec7b finding 13). These are line-pass work, not questions.

### S73. Queen Mirelle's lines (Zac "She has more than just one line")
AGREES. Ch 49 alone gives her many, among them P75 "“You’re early.”", P81 "“I keep my promises. Every one of them. And when this is finished, I intend to enjoy keeping that one.”", P87 "“After this, you’ll get everything you deserve.”", P93 "“Oh yes. Men are so easy to manipulate. For most… it is one thing.”", P101 "“Thanks to Aldoria’s chaos, we can take advantage of that and move everything up. Once my part is finished.”" The packet's "only one line" (S70.2) is wrong; flag it for update.

---

## Section 6. Region speech lock

### S76. Opindale city and court
AUTHOR CHOICE to tick. The page fits the plain baseline; no finding says otherwise. Ash's dock voice and Garr's Texas are the exceptions Zac already named.

### S78. East coastal lands of Opindale (Garran)
AUTHOR CHOICE to tick. On the page Garr is plain almost everywhere (Ch 33 P15, P144 to P163, Ch 43, Ch 51 P80, Ch 53 P85 "How'd the king know to wear the mail?"), with the one "Y'all" in Ch 19 P35. Zac's S66 answer is "Texas". Woford's place is not on the page (only "Sir Evens Garkins of Woford", Prologue P20).

### S79. Hill and mountain country (Neavin)
SETTLED ELSEWHERE by S96 ("Work in the Phonics Spelling") and the corrections list (heavy mountain accent). The page is mostly standard for him; examples in sec4b Ch 32 finding 3 and Ch 34 finding 12, sec5a Ch 35 and Ch 36 findings 21.

### S80. Aldoria and Forgehallow
Level 3 SETTLED ELSEWHERE by S95 ("Work in the phonics spelling."). Levels 1 and 2 are his to tick. The Forgehallow guard of S82 is not an Aldorian or Altisflumen speaker but Dain in disguise (Ch 22 P143 "“Bloody hell, get off me, you ogre.”", P144 "“Dain?!”").

### S81. Stormhaven, the occupied capital
AUTHOR CHOICE to tick; the readers used it as written. Conditioned speech is flat by design, live speech is not. Tevin is live and contracts in Ch 34 ("Alive because I keep my head down.", P253) but not at P268 "They did not just come to kill." (S74 fix); after his reset P301 is flat and stays.

### S82. Altisflumen
AUTHOR CHOICE to tick. One Guide line is wrong, the "Ch 22 guard (Bloody hell)" is Dain (above). The Skyguard is tied to Harmon's command, not Altisflumen, on the page (Ch 46 P27, only chapter with "Skyguard").

### S83. Moradaer (Lysana)
AUTHOR CHOICE to tick. No finding against it. Zac's S69 answer ("Think more native American, know 5 different languages") is a newer voice note for Lysana that the region lock does not yet hold.

### S84, S85, S88, S91. Varek, Ashmark, the small realms, the ancient voices
SETTLED ELSEWHERE by S97 ("A", lock all the proposed flavors). For S88, the page has Baron Rusk of Blackpine at Halvayne's (Ch 35 P218) and Dain's Estmere cover. For S91, Korr's lines have no contractions and the insect images (Ch 43 P92, P94).

### S86 and S87. Serath and Drenthal
AUTHOR CHOICE to tick. Drenthal is on the page only as the missing king in Ch 49 (P186, "since the fourth night"); Countess Talisse appears in Ch 49 only. No finding on either voice.

### S90. The Forgotten Planes (orc speech)
AGREES with the lock where the page has creatures. Joblins make "screeches" and "war cries" but no words (Ch 40 P2, P84). No reader logged an orc line against the lock. Real orc words are Zac's to supply.

### S92. The Zhar'ai
SILENT on speech. Taerel names his people "Zhar’ai" (Ch 25 P23, P46). No Zhar'ai dialect is spoken anywhere. See S108 for the word Zaa'hil.

---

## Section 7. World-building and rules

### S98. Pin or pen (Zac "the ninth time ... it is a pin")
AGREES in Ch 6, CONTRADICTS once. Ch 6 P3 "a pin he did not fully understand", P54 "look at his new cloak and pin", P91 "“The pin. I placed a slice of a yellow shard." Against it, Ch 18 P26 "“It was a pen,” Weslin said." (the only "pen" for the gift). The page never says it is Harmon's house pin marking him as page; that clause is Zac's to add. The Ch 9 P59 retelling has Braden only believing he burned ("the boy thought his skin was on fire"), as Zac said.

### S104. Aurelia's pendant (Zac "Who called it a mindstone")
CONTRADICTS once. Ch 9 P43 "He took notice of a Mindstone pendant that rested just below her throat." (the only "Mindstone" in the book). Everywhere else her shard is her own and the lent one is separate, Ch 11 P72 "The Shard at her throat began to glow as she drew power", Ch 15 P127 "Aurelia was already gently pulling her shard pendant from where it nestled against her collarbone.", Ch 33 P7 Weslin's is "a gift from Aurelia" and P130 she draws "a dull yellow shard" from her satchel.

### S108. Zaa'hil (Zac "That is the name of the people, the race")
CONTRADICTS. Ch 16 P44 to P45 Aymir says "“Zaa’hil.”" and the page glosses it "The eye opens." (only use). The page's name for the people is "Zhar’ai", said by Taerel (Ch 25 P23, P46). And the brother with the Zhar'ai blood is Taerel, not Aymir. Carried to author_choices.

### S109. Luca's weapons (Zac "Did you not read chapter 3")
AGREES. Ch 3 P55 "There is a belt of four that will suit you. Take the belt, not the blades alone. When you throw one, whether it strikes or misses, it will return to its sheath." and P85 "He buckled the dagger belt tight". The variety Zac named is on the page, Ch 14 P69 "one hand on his sword hilt", Ch 20 P132 "He drew a short sword from his side", Ch 39 P175 to P176 "both blades vanished from his grip, reappearing at his side in twin sheaths moments later."

### S110. The poisons at the pass (Zac "Read the book and you will see")
CONTRADICTS itself, Ch 37 against Ch 39, on five points. Ch 37 P158 "“is for the stew. It dissolves clean. No smell. ... It’ll blend and start poisoning the broth in under a minute. Fast-acting. Ugly death.”"; P159 "“This goes in the spice satchel."; P164 to P165 "“They store it in a single keg, west side of the camp."; P167 "“This is for arrows." Ch 39 P17 "pulled the stew orbs from his pouch. One, two, three."; P30 "He slashed a shallow line across three pieces of hanging meat, shoved the rub in fast"; P31 "The ale barrels were stacked near the east wall."; P106 "An hour passed. Nothing."; P135 "“Poison’s taking,” Luca said. “Took long enough.”"; P73 "“The fourth one. Meant for the bread,”" with P71 "“I never used the fourth poison,”" while P7 has archers "dipping arrowheads into the poison vials he’d distributed." Ch 39 P4 "Four poison types. All handcrafted. Each one was built for a different kill, slow, fast, hidden, or loud." The book does not say one thing; Zac picks which chapter stands. Carried to author_choices.

### S113. Summoned or strapped armor (Zac "You can't strap on summoned armor")
AGREES. Ch 28 P142 "Harmon began to strap his armor piece by piece, methodically" is ordinary armor. The summoned set is Ch 23 P125 "As soon as the words left his lips, the sword and his armor were gone."

### S114. Weslin's illusions and Aldrek's sentinel (Zac "I did")
AGREES. Ch 28 P146 Aurelia "There may even be time to teach you an illusion or two." and Ch 33 P12 "True Eyes. Minor Illusion. Glamour." Paid off Ch 46 P98 "He swung. The blade sliced through smoke. An illusion." Aldrek's sentinel, Ch 48 P61 "A divine sentinel, spear and shield in hand, born of faith and old covenants.", with no plant earlier (grep "sentinel", none before Ch 48), which Zac says it does not need.

### S117. Where Riven grew up and played street ball
PARTLY ANSWERED. Grew up, Ch 27 P127 Nyssa "We grew up together. Same orphanage." and Ch 28 P110 Riven "Stormhaven’s my city" (the packet lock says Stormhaven orphanage). Street ball, Ch 42 P213 "“I did. A street league back in Ashgate,” Riven said" (grep "street league", only hit; "Ashgate" only here). Ch 41 P55 has "Ashvale" for a gambling job ("sold it for gambling chips in Ashvale"), and Ashvale is a locked spelling. Whether Ashgate is a typo for Ashvale or a second place is not on the page. Where either sits is not said.

### S118. The Pass survivors, chapel or church, inside or outside the wall
ANSWERED by the page, one word to pick. Chapel, outside the fort, in the ruined town. Ch 25 P134 "survivors huddled within the stone arches of the city’s old chapel", P133 "past the broken outer wall, down into the remnants of the city that hugged the base of the pass". Ch 30 P184 "Let's get you over to the chapel", P189 "a half-standing chapel at the edge of the square", P208 the survivors are "not in the fort". Ch 50 P12 Rockwen "the chapel". Outliers, Ch 26 calls it "church" four times (P34, P37, P46, P57) and Ch 29 P4 "The civilian quarter, boxed in behind the fortress walls".

### S119. Ember Gate and Dunfeather Stables, one gate?
ANSWERED by the page, two gates. Ch 10 P7 they ride through "the spiked gates of the Ember Gate"; P13 the guard sends them "Just around the corner"; P16 the stable sits "half-swallowed by the stone cliffs surrounding the city’s eastern blast gate", an old gate "that now hung permanently open"; P18 "“DUNFEATHER STABLES". "Ember Gate" is only in Ch 10 P7.

### S120. The unnamed city ("Ch 48")
SILENT. The packet label points at the port city of Ch 50 to 52 (Ch 48 names Stormhaven twice, P258, P274). It is never named. Ch 52 P3 "the town tucked along the bend of a wide, steel-gray river ... masts swayed in the harbor", P18 "Barely half an hour’s ride from the port city", P48 "The air smelled faintly of salt, carried inland with the steady wind off the sea.", P196 "the boat turned downstream". Lead only, Riverrun's End, where the Pass team started (Ch 13 P1 to P3) and where the first refugees were sent "south, toward the port city" (Ch 20 P2); against it, Riverrun's End is a lake-and-river port and the road south smells of sea salt (Ch 50 P146). Searches, "Riverrun" (Ch 13 only), "port city" (Ch 20 P2, Ch 51 P83, P121, Ch 52 P18, P48), no place name in Ch 50 to 52.

### S121. The Bastion of Steel levels, and the balcony
ANSWERED in part. The tower has "Thirty-five floors climbed above the ground, and beneath it ... four full sub-basements" (Ch 43 P26). The team goes down into "a vaulted cellar" (Ch 44 P2), then only climbs, "Ahead, a stone stairwell rose into darkness. They began the climb." (P36), until "They advanced quickly into Basement level four." (P99). So the start is below Level Four, never called a level; Ch 43 P30 calls the route's end "the lowest cellars". The balcony is not the Bastion's, Ch 48 P266 "Lightning lit the figure on the palace balcony." while the team was in the tower. Whether Merrick's Forgehallow "Bastion" (Ch 18 P73) is a different place is not said.

### S122. Underlane, undercrawl, Undercircle
ANSWERED by the page. The undercrawl is the criminal quarter below the city, Ch 32 P12 "Led straight to the criminal quarters undercrawl." and P30 "They sealed the main shafts after clearing the undercrawl." The Underlane is a place inside it, Ch 32 P22 "The Underlane." and P23 "What had once been a low, vaulted market tunnel". The Undercircle is the network of people, Ch 34 P266 Tevin "We lost the Undercircle ... Red Cloaks came with fire and blades." and P268 "Whole sectors are gone. Contacts gone. Safehouses gone." The word "gang" is not on the page.

### S123. How bells count the hours
SILENT on the rule. The page gives data that no single rule fits. Ch 2 P74 "“Fourth bell. Tonight. Brackenstall Stables,”" and Ch 3 P81 "“He wants to ride at the fourth bell. Before dawn.”"; Ch 19 P171 "“Outer patrols thin just after the second bell,”" (night); Ch 21 P53 "The 10th Bell hand" (night, a clock face); Ch 33 P51 "tenth bell" (night); Ch 34 P61 "Third bell." (an afternoon tea); Ch 46 P142 "a bell tolled from a distant tower, three slow chimes" (late afternoon); Ch 47 P66 fifth bell; Ch 48 P276 seventh bell at the rescue, dusk. Searches, "bell" in every section, no line states where the count starts or how long a bell is. Carried to author_choices.

### S124. Ch 38 day count
ANSWERED in part, the numbers clash. Ch 38 P72 "Five days since the message. One left." and P95 "Nine since the warning. Eight since the second note arrived. Two since his knees buckled ... And now, the ninth night." Ch 38 P12 "That had been four nights ago." puts Cotter's visit on Ch 24's fifth night (Ch 24 P1), and the second note came that same night (Ch 24 P52 to P53). So "Nine since the warning" can fit Ch 1 (Day 1), but "Eight since the second note" and "Five days since the message" are each a day or more off Ch 24 (four nights). Carried to author_choices with the bells.

### S125. The feast's name, and "the twenty-seventh"
ANSWERED. Both names are on the page in back-to-back paragraphs, Ch 24 P1 "the bells of the fifth night of the Accord Renewal" and P2 "It was the fifth day of the Ten-Day Accord Festival", so the festival is the ten-day feast and the Renewal is what it renews. Ch 38 P4 "The summit reaffirmed the Accord ... Ten days of culture, song, and open tables". "The twenty-seventh" sits on a hall, Ch 24 P1 "The twenty-seventh Hall of Fowther Palace" (only use); the page gives it no other meaning, so it reads as a leftover. Zac's call.

### S126. Length of the ride after Stormhaven, and the season
ANSWERED. Ch 51 P85 Harmon "“We’ll keep to the back roads, away from the river and towns unless we need supplies. Three, maybe four days if the weather holds.”" Season is winter, Ch 50 P98 "the pale winter light", P125 "a stand of winter-bare birches", Ch 52 P13 "the pale sweep of winter sky", P46 "frost creeping over the roadside grasses". Ch 51 is all snow (P1 "No footprints broke the snow’s thin crust."). Snow has been on the Pass road since Ch 13 P1. Ch 53 P140 has "four days on" from the feast's end.

### S127. Veydrassil, Red Cloaks, former Brotherhood
ANSWERED, two groups plus a third force. The Veydrassil are the Red Cloaks, Ch 32 P40 Ash "So that’s what they look like without their red cloaks." and P60 Harmon "They’re Veydrassil ... Followers of Lucent. Fanatics." The Brotherhood is separate, Ch 8 P64 "“If that’s true, then the former Brotherhood won’t be far behind. Where the Red Cloaks go, the old hounds follow", and Talron in Ch 45 P125 "“Then more came. Reinforcements. Not Red Cloaks. Not Brotherhood. Men in strange armor, faces I’d never seen.”" First mentions are earlier than the packet said, Brotherhood Prologue P22, Veydrassil Ch 1 P111.

### S128. Merrick's enforcers, the Forged
ANSWERED for Forgehallow, SILENT for Rouric. Ch 23 P87 "The body of the Forged brute" and P113 "Three figures surrounded him, Forged, Merrick’s men."; Ch 24 P71 gives their sigil (a "serrated black star over a silver flame"). Rouric's men in Ch 52 are "Gray half-plate dulled by grime, no crest, no color" (P94), and the word "Forged" is not in Ch 52 (grep). The Guide's "Merrick's Forged" for Rouric (S70.12) is not on the page.

### S129. Dwarves, ogres, lizardmen
ANSWERED. Ogres exist, Ch 10 P31 "Harmon took the claim ticket from the half-ogre" and Ch 37 P38 Taerel "“No ogres?”" as a routine road threat (grep "ogre", Ch 10, 11, 22, 37, 38, 46). Dwarves are past builders, their work still in use, Ch 43 P30 "a maintenance tunnel built by dwarven engineers long ago", Ch 44 P30 Ash "“Always something with dwarves.”", Ch 45 P66 "A Dwarven self-load"; nothing says any live now, which fits Zac's S11 "the history of Dwarfs". Lizardmen exist, Ch 51 P103 "four shapes broke from the treeline, scaled, long-limbed, eyes like burnished copper. Lizardmen." (grep "Lizard", Ch 51 and Ch 52 P1 only).

### S130. The smoking black blood creatures in the tunnel
ANSWERED, separate from Joblins and unnamed. Ch 37 P93 "“Three… maybe four of them. Not orcs. Not human. Too small.”", P96 "lean, feral things with sinewy torsos and insectile jaws", P97 "Blood, not red, but black and smoking, splattered the wall." The Joblins are named on their own eight paragraphs later, P105 "Dozens of Joblins moved about in rhythm, hauling crates". The Ch 44 hounds are close in look ("dripping black ichor that hissed as it struck the floor", P177 to P178) but never joined to them.

### S132. The Nine as knights (Zac "they were dragons ... read the book")
CONTRADICTS, and the line is in Ch 53, not Ch 48. Ch 53 P63 ""The Nine were knights before there was a shared empire," Harmon went on." and the same paragraph "Men of tremendous ability in their age. Korr among them." "Korr among them" also makes Korr one of the Nine, against the Guide's "a knight of the Nine, not one of the Nine" and the Epilogue P5 "Sythrael Korr commands in our name. Your knight returned to you." "shared empire" is also a name-lock slip for Shattered Empire. The page never says "the Eight" anywhere (grep), and "the Nine" is only in Ch 53 P61, P63, P65. Carried to author_choices.

### S133. Aurelia's story of how shards formed (Zac "leave her story alone")
AGREES, no reader logged a change. Nothing to do.

### S135. Zhalor the Whisper and Zhaelor the General
SILENT on any link. "Zhalor" is in no chapter (grep, every file, none); "the Whisper" as a title is in no chapter (grep, none). "Zhaelor" is the Epilogue only (P2 to P20), and the page never calls him a general. Old-doc names only.

### S137. A second, true name for the Heavenly Plane
SILENT, an author choice. The page names it once, Ch 20 P111 "four planes: the Material, the Heavenly, the Infernal, and the Ethereal" and P112 "the Creator intended to seal the Heavenly as well". Grep "Heavenly", Ch 20 only. No other name.

### S138. Glowshard, glowstone, amber-glow crystal, dull-blue crystal
ANSWERED as four uses, probably one family of light crystals, never joined. Ch 19 P1 "dimly lit by amber-glow crystals humming inside wire-caged housings overhead" (Merrick's halls); Ch 21 P101 "a single flickering Glowshard, which he’d cracked earlier and wedged near the wall" (one carried, cracked to light); Ch 22 P80 "small crystals pulsed from above, dull blue and rhythmic"; Ch 22 P133 "soft white glowstones set into the ceiling" and Ch 23 P38, P65 glowstones in the cells. Grep, those chapters only. Whether they are one thing in different colors (shards have only colors, S104) is Zac's call; the page does not say.

### S139. Rifles for both brothers, and the rifle that cracks
ANSWERED, yes. Ch 13 P2 "Taerel kept his rifle slung tight across his back" and P60 Aymir "pulled his rifle from the saddle scabbard". The crack is in Ch 52 (the packet's "Ch 48"), P165 "A crack split the air. Sharp, clean. One of the crossbowmen at the far end of the dock dropped without a sound, a hole in his helm.", P166 "another shot echoed", P167 "The brothers had come." Ch 40 P96 "CRACK, CRACK rang out, and Taerel found his mark this time".

---

## Section 8. Book 2 and beyond

### S140. The Book 2 note names (Nessa, Alura, Dane, Wedburn, Aldrit, Kane Ederic)
ANSWERED for the book's spellings. None of those six spellings is in any chapter (grep "Nessa", "Alura", "Dane", "Wedburn", "Aldrit", "Ederic", none). The page names are Nyssa, Aurelia, Dain, Weslin, Aldrek and Edric (King Edric Wymark, Ch 5 P4). The reading in the question fits every one; the old CLAUDE.md lines should use the page spellings.

### S141. Lucent's necromancer lieutenant, man or woman
SILENT, an author choice for Book 2. Grep "necromancer", "army of the dead", none. The nearest line is the mirror, Epilogue P10 "I will dispatch another hand. A different servant will see to him." and P11 "“Another hand? Another lieutenant?”", with no pronoun for the new servant.

### S142. "hidden from her", who is her
SILENT. Epilogue P12 ""Hidden from even you, as you were hidden from her. My reasons are my own."" Grep "hidden from", Ch 37 P41 and P117 (the cavern, not bearing) and Epilogue P12. Context lead only, Zac's correction that the mindflayer hijacked Aurelia makes her the one woman on the page Zhaelor was hidden inside. Carried to author_choices.

### S143. Does Riven come back in Book 2
SETTLED ELSEWHERE by the packet lock ("Believed dead ... No body was found. His death is revealed in Book 2."). The page matches, Ch 52 P123 "he shoved Dain sideways, stepping square into the crossbow’s line", P125 "Then he toppled over the rail. The river swallowed him whole", P127 "But the current gave nothing back." Whether he returns is Zac's.

### S144. Does Harmon learn of Edric and Mirelle's plan
SILENT. The plan is on the page (Ch 49, Mirelle P101 and P103 "“…your father’s dream, your bloodline’s right, will be fulfilled.”"). Harmon in Ch 53 reports only the attempt and Drake (P80 to P84); nothing shows he knows the plan. Book 2 is Zac's.

### S145. Does the new company get a name
SILENT. Ch 53 P92 "“What we're building isn't a company of soldiers.”", P148 "what we've built here", and Adin is "the master of shadows" (P90), a role. No name anywhere.

### S146. Where Lysana is laid to rest
SILENT on the place. Ch 50 P133 "“We bring her home first. Whatever ‘home’ can mean, this is far from where she wanted to be.”" and P134 "They'd ask when they reached the port. Someone would know." Ch 52 P192 her body goes aboard the boat. Ch 53 P148 ""We buried friends."" Searches, "Lysana" in Ch 53 (P74, P98, P135, P140), "buried" (Ch 53 P148 only). No place.

### S147. Aurelia's answer to Harmon, and her Book 2 plan
SILENT. Ch 53 P98 "Aurelia, still fighting her way back at my manor with Neavin at her side, which is the only reason the two of them aren't in this room." Her answer to "Who stands with me?" is not given. The Book 2 line is Zac's corrections note (the mindflayer hijack).

### S148. Garkins in Book 2
SILENT. "Garkins" is in the Prologue only (grep, whole book; Prologue P20 "His replacement is on the road even now. Sir Evens Garkins of Woford."). Zac's S22 and S26 answers want him worked into Book 1 and leave his end open. Carried to author_choices.

### S149. Ting and Qing, and Corvin Vellas
SILENT. Grep "Ting", "Qing", "Corvin", "Vellas" over every chapter, none. Old-doc seeds only.

### S150. Mjakazi's hidden sword
PARTLY ON THE PAGE as memory, not as an object. Ch 4 P33 "His hands were wrapped in fresh bandages. Harmon knew those hands had once wielded a sword that could carve through men like paper." and P56 Mjakazi "For all you knew, I could’ve picked up my sword the day after and gone right back to being the monster I was." No hidden sword is shown. The bandaged hands are never explained (book-end thread 15). Plant or not is Zac's.

### S151. New Book 2 characters from known regions
Not a book question, a process agreement. Nothing on the page bears on it.

---

## S152 to S163. Pass-level questions (sheet heading not confirmed; the sheet's Section 9 edit-card rows are S164 to S169)

### S153. The Ch 16 "avoiding" talk, and who says "That's the anchor"
ANSWERED for the second, SILENT for the first. Ch 16 P151 "“That’s it,” Taerel said, fingers tightening on his scimitar hilt. “That is the anchor.”" Grep "avoid" in Ch 16, none. The brother beats on the page are P10 "“Or should we recall the winter fair four years ago?”" and P21 "Taerel gave Aymir a knowing look as Luca walked away from them."

### S154. The three-fingered Brotherhood commander, Korr's body?
SILENT. Ch 50 P84 "“Their leader, tall, broad, with scars down his jaw, wore the old Brotherhood coat." and P85 "“On his left hand, three fingers were gone to the knuckle." Searches, "three fingers", "missing fingers" (Ch 50 P85 only), "Brotherhood coat" (Ch 50 P84 only), "Korr" near hand, finger, scar, jaw (none). Talron's Korr was a Red Cloak commander, Ch 45 P144 "“He was our commander. Until then.”", who came back "changed. Taller. Paler." (P148). The page does not tie them. Carried to author_choices.

### S155. Survivor counts, six, nine, ten
SETTLED ELSEWHERE by the drift lock (counts drift on purpose). Page, Ch 15 P33 "Six more tied to trees.", Ch 16 P36 "Nine prisoners were lashed to them", P49 a tenth carried in, Ch 17 P28 "Ten survivors". Zac's S28 adds that these were Garkins's people, which the page does not yet say.

### S156. Dain with the horses, and the twelve guards
SETTLED ELSEWHERE by S4 for the horses (see S4). The twelve guards remain, Ch 23 P11 "“Blocked by twelve guards standing watch over the vault corridor. They're not forged, but they’re elite." against Ch 22 P132 to P134, where the team crossed the vault floor and met none. Ch 22 P32 "Ash’s fire had driven most of the guards topside" could carry it, but Dain does not say so. Author's call (sec3 Ch 23 finding 3).

### S157. Harmon unconscious while Weslin relays
SETTLED ELSEWHERE by S7. See S7; the Ch 25 P106 line is still in the file read.

### S158. Aurelia feels useless and wants more, where does it go
SILENT, an author choice. Candidate spots on the page, Ch 51 P93 "Aurelia had her head in her hands, crying. She had been since the city. She didn't know what was real anymore and what was bleeding in from Stormhaven." and P35 "Something had been built over Stormhaven, and it was still standing, and she could still feel the edges of it from here." Ch 53 P98 has her absent. No line says she feels useless.

### S159. Mimic family and real family, unmistakable?
ANSWERED, it is said outright. Ch 47 P183 "The mimics came at them together, which meant there had never been a family here at all." and P186 Nyssa "“These are some kind of mimic, nothing I have ever seen.”" The real family is Ch 48. The only risk is the reverse, P183 can read as "the family is not in the tower", so Ch 48 lands as a surprise. A choice, not a fault. One small open point, which mimic is "the mother" who weeps first (Ch 47 P178 to P179) is not said.

### S160. Ch 7 clan description words
AUTHOR CHOICE. The teams are not smaller and every person stays. No reader logged the description words as a fault; whether to shorten them is Zac's.

### S161. Named soldiers at the pass, a line each for Halden and Mira
ANSWERED, they already have lines. Ch 39 P79 Mira "her shaved head" and P144 first to loose; Halden P79 medic "the way a priest talks", P103, P107. Dorn P78, P102, P179; Fenrick P78 "barely seventeen", P114, killed Ch 40 P14; Brant Ch 39 P79 "Older, lean, carrying a limp like a souvenir". Brehn is Ch 37 only, and is named at P162 before his introduction at P171 (a Polish fix).

### S162. Trim the Rouric torture, how much
SETTLED ELSEWHERE by S12 ("I just wanted to make sure to hammer home the point ... it would cause PTSD for Dain") and S171 (nothing cut for length). The repeats, as data, Ch 52 P146 and P154 "Every scream. Every drop of blood."; P172 "Every time you close your eyes" twice. The PTSD is seeded in Ch 53 P127 and P153.

### S163. Weslin gives orders in Ch 22 while Garr holds command
ANSWERED, the premise is off. Garr is not inside the prison in Ch 22 (grep "Garr" in Ch 22, none); Ch 21 P56 "Garr’s in position" is outside. Inside, Weslin makes small calls, Ch 22 P42 "“Help,” Weslin said, calm but firm. “Find the keys. In and out, remember?”", and explains the link in three short speeches (P69 to P71). Ch 21 P23 gives Garr point "Once boots hit the street". No clash; whether a fourteen-year-old steers inside is Zac's call.

---

## Section 10. The guide, length and structure pitches

### S172. Adopt Prompt Master v3 for the line pass
Not a book question. Nothing on the page bears on it.

### S173. Pitch 1, merge the Ch 34 and Ch 35 believer scenes
SETTLED ELSEWHERE by S8 ("Not the same, but more of the same.") and S171. Leave both.

### S174. Pitch 2, move the Pass aftermath
SETTLED ELSEWHERE by S9 ("it is shown, it is at the end of the battle, he just walks off"). The aftermath sits in Ch 50 (P1 to P155).

### S175. Pitch 3, trim the Bastion puzzles
SETTLED ELSEWHERE by S11 ("I was trying to build tension, and just didn’t want everything to be a fight") and S171.

### S176. Pitch 4, a trace of Torn
ANSWERED in part, the traces exist. Ch 32 P106 the robed figure; Ch 27 P139 to P140 he rides south; Ch 46 P70 Torn claims the warning to the nobles and the loft note, which match Ch 35 P253 ("“We knew, of course. From the moment you stepped onto the stones with your borrowed silk and farmer’s perfume.”") and Ch 36 P252 to P253 (the note on the doorframe). No silent Harmon reaction when Torn runs in Ch 28 is logged. Whether to add one tell is Zac's.

### S177. Pitch 5, the small-team case and the Ch 8 briefing
SETTLED ELSEWHERE by S171 (nothing cut for length) and the recruit-roll ruling. The argument is in Ch 2, Ch 5 and Ch 8.

### S178. Pitch 6, Talron at the end
SILENT on his end. Last on the page Ch 51 P21 "in the back with Tarlon. Tarlon had one hand on the cart rail and his eyes on the woods." (spelling slip for Talron); before that Ch 48 P242 "Talron rode in the front corner of the cart, silent and stiff". No Talron in Ch 52, Ch 53 or the Epilogue (grep). Never released or dropped off. Carried to author_choices.

### S179. Pitch 7, Weslin's ward win and failure
ANSWERED, both are on the page. Win, Ch 21 P135 "There. See the bend? Just left of center. The break in the symmetry. That’s your anchor." Failure, Ch 22 P63 "“Yeah. It’s a ward. I… I missed it.”" and P71 "“And now the link’s severed." Trimming Ch 23 falls under S171.

### S180. Pitch 8, who knows Adin is a Ringbearer
SETTLED ELSEWHERE by S6 and S15. See S6 and S15 for the two Ch 53 lines against it.

### S181. Pitch 9, shrink the Ch 20 hunt and stew
SETTLED ELSEWHERE by S171.

### S182. Pitch 10, hold Lucent's name, one leave-you-alive line, name the fort
AUTHOR CHOICE for the name and line; the fort half joins Zac's S1 offer. The Prologue never names its fort (P1, P13, P20), and Ch 50 P78 Vey says "“Fort Dreknor garrison… Forgotten Lands side.”" Carried to author_choices under S1.

### S183. Pitch 11, Ch 1 pasted sentence, the pass news, the island plan
ANSWERED for the pasted sentence, a Must fix. Ch 1 P15 "Weslin wobbled, caught himself, and looked over the disaster: scattered beads, crooked armor plates, and one lonely spear rolling slowly into the shadowed edge of the hall." is repeated word for word at P19; delete the P19 copy. The island plan is S206.

### S184 to S186, S189, S190, S197 to S199, S202. The merge and trim pitches
SETTLED ELSEWHERE by S171 (nothing cut for length), with these page facts for the line pass only. S184, Ch 15 retells Ch 12. S185, Ch 19 P144 "Harmon handed the note back to Aldrek." then P157 and P158 two men hold up the same note with the same image (a Should fix, keep one). S186, Ch 38 runs the ballroom in two stretches with two clocks (P72, P95), and the count is S124. S189, the three Riven and Nyssa talks in Ch 41 (the ledge P10 to P58, the statue P81 to P116, the bolt-hole P173 to P194). S190, Ch 52, see S162 and S12. S197, Ch 51 ends on the Lizardman horde after the split (P83 to P96). S198, Ch 36 marks the second pass as deliberate, P161 "One pass to empty the room. Now, a second to find what the first missed.", and the shove is P237. S199, the awakening retold in Ch 9 P59 matches Ch 6. S202, Ch 10's three place descriptions.

### S187. Pitch 15, a consequence for Garr turning Luca's messages face down
AUTHOR CHOICE. The page, Ch 27 P19 Garr "turned the stack of folded parchments face down without reading them" and P23 "I said ignore them"; Ch 28 P118 to P119 Harmon wakes and works the stack ("He just brought his ink and sat down beside the parchment stack without a word"). No one pushes back on Garr. Tied to the Ch 25 fix (S7).

### S188. Pitch 16, does Harmon hear Luca's poison plan
SILENT. Ch 32 P195 Weslin announces "He has news and a plan. He wants your input." but the relay never states the plan (a Should fix in sec4b). Ch 32 P195 to P209 has no "poison" (grep Ch 32, none; Ch 31 P119 to P137 holds the plan). Ch 33, Ch 34 and Ch 36 have no relay (grep "Luca", "bracelet"). Ch 37 P153 Luca reports to Weslin; no line shows Weslin receive it. Harmon never hears it on the page.

### S191. Pitch 19, Ch 53 retelling, the assassin turn, Adin's "tonight"
ANSWERED for "tonight", a Should fix. Ch 53 P87 ""The note that put the mail under the king's coat tonight."" while it is morning days after the feast (P1 "the pale warmth of morning", P140 "four days on"). Replace "tonight" with "that night". The retelling falls under S171. The assassin turn's setup on the page is S17 (Ch 24 P113, Ch 38 P79 to P87, Ch 49 P77 to P85).

### S192. Pitch 20, Ch 48 split once, balcony climax, plant the sentinel
SETTLED ELSEWHERE by S114 for the sentinel (a known spell, no plant needed). The rest falls under S171.

### S193. Pitch 21, did Edric and Mirelle stage Drake's attempt
SETTLED ELSEWHERE by S10 ("They only used it. They couldn’t stage it as the family was really taken hostage back in Stormhaven."). The page fits, Ch 53 P84 "His family was reached in time. They're alive.", Epilogue P7 "They were recovered".

### S194. Pitch 22, move Weslin's squire oath, merge the violet flashes, Aurelia at the pond
AUTHOR CHOICE. The oath is right after the kill, in the loft, Ch 46 P117 "“You are my knight. And I am your squire. I will carry your orders, guard your back, and rise when you fall." and P119 "He summoned his sword and touched both shoulders of Weslin, "I accept."" Moving it is Zac's call; nothing on the page breaks.

### S195. Pitch 23, Ch 40 Taerel's miss, second rescue, orb count, why the twelve rise
SETTLED ELSEWHERE for the cuts by S171. Two page facts remain. The orb count, Ch 40 P27 "pulled free two black, fist-sized orbs", P64 "Taerel hurled the second orb.", then P68 to P69 "“Great shot! Tell me you’ve got one left or we’re all screwed!” / “Last one,” answered Taerel." (Polish). Why twelve rise, P72 to P75 "Twelve total were now standing." and P76 "The poison hadn’t just failed, it betrayed them."; the page gives no reason. Carried to author_choices with the poisons.

### S196. Pitch 24, show Nyssa cutting Dain's hair
SETTLED ELSEWHERE in part by S12 ("I didn’t say when or how she got the lock"). The Epilogue does say when, P46 "A lock of his hair she had cut that night, when she thought he might not live." Ch 52 shows no cut (grep "lock of" in Ch 52, none; nearest P194 "Nyssa brushed his hair back with shaking hands before pulling away"). Adding the cut on the page is Zac's choice.

### S200. Pitch 28, Luca's shadow step shown, named, then new in Ch 20
ANSWERED, the page builds it. Ch 13 P43 "He stepped sideways into the shadow of his horse and disappeared."; Ch 15 P158 Weslin "He is the Shadow Walker." with Harmon P159 "“I’ve only ever heard the stories."; Ch 20 P31 the brothers already suspect ("“About him being a Shadow Walker? Yeah.”"); Ch 20 P103 the new thing is rank, "“I’m not a Shadow Walker. I’m the Shadow Walker. The first." It reads as a build, not a repeat.

### S201. Pitch 29, why dusk, and what the team does with the staff and survivors
SILENT on dusk. Ch 17 P65 "“For us, we need to have this done tonight. At dusk, we will breach the prison." Grep "dusk" Ch 9 to 21 (Ch 11 P46, Ch 12 P110, Ch 17 P65, Ch 19 P174, Ch 21 P1), no reason. The survivors are answered in Ch 20 P2 "When dawn came, they pointed the refugees south, toward the port city". Where the first staff goes after Ch 16 (in the burlap sack, Ch 16 P215) is not said (grep "staff" Ch 20, 25, 26).

### S203. Pitch 31, the water clue
SETTLED ELSEWHERE by S8 ("that was the water thing was, fake news ... a red herring"). Leave it.

### S204. Pitch 32, two bandit inventories
CONTRADICTS itself, Ch 29 against Ch 31. Ch 29 P35 "jerky and tonics, bandages and sealed vials" and "dried fruit and field oil, bundles of cloth wrapped clean", with a trap, a rifle shot and two bandits killed (P25 to P38). Ch 31 P18 Taerel "I shadowed them for a while. Waited until two of them wandered from the fire. Took them quietly, grabbed what I could." with a different haul (P44 to P47, "dried rations, hardtack, spiced jerky", "cooking tins. Tarnished silverware. A cracked flintbox."). The wounded arm is right in Ch 29 P53 and left in Ch 31 P6. Carried to author_choices.

### S205. Pitch 33
SETTLED ELSEWHERE, same as S150.

### S206. Pitch W1, Harmon's island plan
SETTLED ELSEWHERE by S2 ("he put in on the back burner as more pressing issues happened"). The page, Ch 1 P92 "“There is one more service I would render, sire. I would not fade into idleness. To the northwest of Kensington lies an island, scarcely charted.”" No later mention by Harmon (grep "island", Ch 1, Ch 4 P4, Ch 49 P123). Zac's S13 wish list for Ch 53 includes "his release from servers", which is where it could return. Carried to author_choices under Ch 53.

### S207. Pitch W2, end the Epilogue on the mirror scene
AUTHOR CHOICE. The page ends on Nyssa, Epilogue P61 "The lanterns guttered out. Darkness took over the whole warehouse." The mirror scene is P1 to P21.

---

## NOT READ
Said plainly, what this compile read and did not read.
- `sec7b_findings.md` was read whole. For sec1 to sec7a, the QUESTIONS THE TEXT DOES NOT ANSWER, packet-update and NOT READ parts were read whole. Their "Answers this chapter settles" blocks and finding lists were NOT read line by line; they were reached by grep on S numbers and key words, and each hit line was read in full. An answer filed there without an S tag or key word could have been missed. A keyword pass was run for the SILENT entries (S144, S145, S147, S158, S187, S188) and found one more line for S188, now added.
- `blank_questions.txt` was read whole. `zac_canon_packet.md` lines 1 to 814 were read whole. Lines 815 to 1088 were seen only as the question headers and ZAC ANSWER lines (the "Where this comes from" and options text was not read). Lines 1089 to 1660 (the S164 to S169 sub-rows) were checked only for structure and for Zac's scold phrases; they are not compiled here and are answered chapter by chapter in the section findings files.
- The chapter files were not reread. This compile grepped them for S49 (every "charm" hit read in its paragraph), S135, S137, S138, S140, S141, S149, S150 and the S19 "re-signing" line, and read Epilogue P10 to P12.
- Quote check. Every quoted span in both files was split on ellipses and matched, quote marks ignored, against `numbered\ch_*.txt` and the packet by script (436 fragments). All matched except Zac's own or Guide words used as labels ("a knight of the Nine, not one of the Nine" is Story Guide Draft 3 line 402) and search terms. The paragraph number beside each quote was not machine-checked.
