"""Iconik 与 Bandai Namco 独立原版 Windows SteamVR。《异境回响》的黑暗小六、奇境、音乐盒、堆书的老师、列车长、道具和实装 VR 设置。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("LNVR_CN", "Bandai Namco 正式简中 Steam Windows SteamVR 本体",
           "https://store.steampowered.com/app/2482940/Little_Nightmares_VR_Altered_Echoes/?l=schinese",
           "official_store", "中文游戏名、黑暗小六、奇境谜团、第一人称和本体平台"),
    source("LNVR_RELEASE", "发行方正式 PCVR 发布",
           "https://en.bandainamcoent.eu/little-nightmares/news/help-dark-six-her-quest-little-nightmares-vr-altered-echoes-available-now",
           "official_release", "2026-04-24 SteamVR 与独立剧情、车站、列车长"),
    source("LNVR_PRESS", "发行方对奇境、音乐盒、学校、列车站的实装介绍",
           "https://blog.playstation.com/?p=416601",
           "official_guide", "同一已发行本体的会重复的楼梯和门、音乐盒、老师书柱、车厢客人"),
    source("LNVR_PATCH", "Bandai Namco 与 Iconik 正式五月更新",
           "https://en.bandainamcoent.eu/little-nightmares/news/little-nightmares-vr-altered-echoes-may-update",
           "official_release", "PC 可关闭兜帽遮罩与平滑转向，抓取、攀爬与手持物"),
    source("LNVR_QA", "发行方的独立原版玩法说明",
           "https://en.bandainamcoent.eu/little-nightmares/news/little-nightmares-vr-altered-echoes-game-specific-qa",
           "official_guide", "爬、弯腰、触碰物体，黑暗小六与 SteamVR； 首发设置后有更新"),
    source("LNVR_NIGHT", "发行方关于黑暗小六和音乐盒的故事资料",
           "https://en.bandainamcoent.eu/little-nightmares/news/the-nightmare-first-person-little-nightmares-altered-echoes-brings-the",
           "official_guide", "黑暗小六、瘦长人和老师是奇境居民，音乐贯穿各章，手可推弄玩具"),
    source("LNVR_ACTUAL", "完整原版 Steam Windows PCVR 游玩录像",
           "https://www.youtube.com/watch?v=N3xmZZT99tY",
           "firsthand_gameplay", "PC 本体学校、车站、玩具互动、场景和音乐盒；核实与其他作品区别"),
    source("LNVR_ACH", "Steam 同游戏的官方成就页",
           "https://steamcommunity.com/stats/2482940/achievements/",
           "official_guide", "儿童歌、旅人歌、爬绳、照片、学校和旅程收藏"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("first_transmission", "黑暗小六初见奇境的第一人称", (
        ("黑暗小六第一次走到奇境里，门和楼梯看起来都很像。你会先留意什么？",
         "先找哪边有音乐盒的声音|回头比一下两条楼梯的摆法|让视线跟着眼前的变化走，过一扇门再看", "s p w", "LNVR_PRESS LNVR_CN LNVR_ACTUAL"),
        ("头显里，门框比小六高出很多。初到陌生房间时你会怎么逛？",
         "抬头看全屋子的高度|先看地面有没有能拿起的小东西|沿听见的旋律继续，想早点碰到音乐盒", "a i q", "LNVR_CN LNVR_NIGHT LNVR_PRESS"),
        ("从一段几乎一样的过道回到楼梯，你分不清自己是否走过。接下来怎么比？",
         "先看门边和屋内有没有不同|留一会儿听一下旋律和别的声响|去下一扇门看眼新的房间再决定", "p s w", "LNVR_PRESS LNVR_NIGHT LNVR_ACTUAL"),
    )),
    ("school", "老师、成柱的书与空教室", (
        ("走进学校，老师堆起来的书像柱子一样挡在前面。你先想看哪里？",
         "站一下，看看书柱把房间分成了几块|看看第一人称里书有多高|继续往开着的地方走，等再找到旋律", "p a q", "LNVR_PRESS LNVR_ACTUAL"),
        ("空教室安静下来，桌子和书都在身边。你愿意怎么用这点时间？",
         "看一眼那些比自己宽很多的课桌|先用手试试近处能拿的游戏物件|听教室里的声音，等自己认出这段节奏", "a i s", "LNVR_PRESS LNVR_QA LNVR_ACTUAL"),
        ("从学校的书堆中绕出来，你还有个角落没看。会做什么？",
         "在这个虚构空间多看看没认清的长廊|按眼前的路继续，先看下一幕|停一下看看书柱和教室外的比例怎么变", "w q a", "LNVR_PRESS LNVR_ACTUAL"),
    )),
    ("train", "列车车站、客人和列车长的叙事", (
        ("初到火车站，和之前的教室很不一样。你看故事时最想先看什么？",
         "站在站台，看车和灯的比例|听车厢和站内各是怎样的声音|去看看游戏怎么交代列车长和乘客", "a s o", "LNVR_RELEASE LNVR_PRESS LNVR_ACTUAL"),
        ("车厢里的客人都在沉睡，而你刚听到音乐。你接下来想做哪件事？",
         "看看这些客人为什么会在车上|顺着旋律去看下一段房间|停一下，认清车窗外和车厢内的感觉", "o q a", "LNVR_PRESS LNVR_NIGHT LNVR_ACTUAL"),
        ("列车站这一章你已经熟悉一点了。再来时愿意把时间多留给什么？",
         "看经过的车站陈设，比第一次多逛一段|留意虚拟列车长出现前后画面怎么变|看看这章旋律和车厢声音怎么叠着传过来", "w s a", "LNVR_RELEASE LNVR_PRESS LNVR_ACTUAL"),
    )),
    ("box", "反复出现的音乐盒和它带来的声音体验", (
        ("第一次听见音乐盒，但东西还没进视线。你此时更想怎么做？",
         "跟着旋律慢慢找|先在眼前的房间多看一圈|等静一点，再留心声音从哪个方向传出来", "q w p", "LNVR_PRESS LNVR_NIGHT"),
        ("音乐盒终于在手边了，你想怎么用这几秒？",
         "看看盒子的样子和小手放在旁边的比例|多听一遍熟悉的那段旋律|接着走，想看它出现之后场景怎样变", "a h s", "LNVR_PRESS LNVR_NIGHT LNVR_ACTUAL"),
        ("不同地方又响起同一段音乐盒旋律。你通常先留意什么？",
         "想想它跟黑暗小六的故事在哪里接上|看眼前的房间跟上次听见时有什么变化|继续找音乐盒，等遇见后再想前面", "s p q", "LNVR_NIGHT LNVR_PRESS"),
    )),
    ("hands", "玩具、手持物与早期真实互动", (
        ("你看见一件能拿起来的玩具，旁边还有没走完的过道。你会先做什么？",
         "拾起来看一看，再决定留不留|把玩具轻轻放回去，先去看新房间|试试另一件道具，看看头显里反馈有何不同", "a q i", "LNVR_NIGHT LNVR_QA LNVR_ACTUAL"),
        ("小六的手边放着比你想的更大的物件。你准备怎样碰它？",
         "先拿起来近看，把外形记住|试一次放下，看看动作是否合手|先看这件东西跟周围的游戏谜面有无关系", "a t p", "LNVR_CN LNVR_QA LNVR_PATCH LNVR_ACTUAL"),
        ("你刚从一个需要弯腰的游戏空间出来，下一段用手拿东西。想先适应哪个？",
         "在原地练一下拿和放|确认转身的感觉合适，再走|先看清新地方和旁边能碰的道具", "t y w", "LNVR_QA LNVR_PATCH LNVR_CN"),
    )),
    ("collect", "主题收藏与已核实成就", (
        ("已经找到一项属于这章的收藏，旋律也在往下一段走。你会怎么用这点时间？",
         "继续在附近看看，有没有另一项|先听旋律接上本章剩下的部分|把刚找到的东西看几眼，再决定去哪", "c q a", "LNVR_ACH LNVR_PRESS"),
        ("学校里有能找到的儿歌，你也可以继续走剧情。你先选哪边？",
         "往故事还没走到的地方去|顺着眼前的书和小房间看看，有没漏听一段|把房间认全，晚点再来找收藏", "q c w", "LNVR_ACH LNVR_PRESS LNVR_ACTUAL"),
        ("车站的旅人歌让你想再回来找一次。现在剩些时间，你想怎么分？",
         "先去看这章里没看过的站内空间|找完成这局还缺的收藏|顺着故事离开站台，看看后面的音乐盒", "w c s", "LNVR_ACH LNVR_PRESS LNVR_NIGHT"),
    )),
    ("comfort", "已实装的兜帽遮罩和平滑转身", (
        ("PC 版五月更新后能关掉头边的兜帽遮罩。你开局想怎样选？",
         "保留黑暗小六的兜帽，喜欢被画框围住的感觉|关掉遮罩，想一次看清房间两边|切一次做比较，再留适合自己的样子", "r a p", "LNVR_PATCH LNVR_CN"),
        ("在书柱间转身觉得太顿。你会怎么给今晚这一段设置？",
         "进控制把平滑转身试一下|留在用惯的分段转身，只调整自己观察速度|选一个较空的房间，站稳了试几次再走", "i h t", "LNVR_PATCH LNVR_QA LNVR_PRESS"),
        ("第一次拿起游戏道具时，视野里外差很多。你想先调哪里？",
         "把手腕和拿东西动作练顺再说|看辅助设置，试一下头显视野的感觉|用默认画面待在这个房间里，先认物件", "t y w", "LNVR_PATCH LNVR_QA LNVR_CN"),
    )),
    ("identity", "黑暗小六自己与小六的故事", (
        ("刚知道黑暗小六在找另一半，你最想接着做什么？",
         "留神后面哪些场景能跟小六联系起来|走到下一段，看两个人会不会在同一幕出现|先去摸一摸房间里的小物，再看故事", "p s i", "LNVR_NIGHT LNVR_RELEASE LNVR_CN"),
        ("在奇境又出现似曾相识的地方时，你最想追哪条线？",
         "看黑暗小六现在怎样认识自己|回想哪处游戏摆法跟上次一样|跟到音乐盒前，想知道旋律要把她带去哪里", "r p s", "LNVR_NIGHT LNVR_PRESS"),
        ("前几幕已经一再响起同一首曲子。现在你觉得自己该先关心什么？",
         "黑暗小六为什么一直想赶去|这次听见旋律的是学校还是车站|身边新房间有什么能看的游戏物件", "s p w", "LNVR_PRESS LNVR_NIGHT LNVR_ACTUAL"),
    )),
    ("memory_scale", "回顾第一人称比例和场景差异", (
        ("记得第一人称变成小六那么矮时，哪个景最能说明这种感觉？",
         "学校的书柱像高墙|车站里的车窗抬头才看见|整排门和阶梯像看不到头", "a w r", "LNVR_PRESS LNVR_CN LNVR_ACTUAL"),
        ("只留一张《异境回响》的画面，你挑哪张？",
         "头显里抬头看空教室|车站灯光碰到车窗那阵|黑暗小六的手刚摸到音乐盒", "a w i", "LNVR_PRESS LNVR_ACTUAL"),
        ("回想曾经一转头看到巨大的东西，什么最让你记得？",
         "近处物件在手旁显得太大|同一房间的另一侧还有没看的门|第一次站在大空间里听见小小的旋律", "r w a", "LNVR_CN LNVR_PRESS LNVR_NIGHT"),
    )),
    ("memory_music", "记得自己愿意再跟旋律的理由", (
        ("哪次音乐盒响起，最让你产生继续往前的念头？",
         "我想弄清声音从哪个奇境房间出来|我想知道黑暗小六怎样找回另一部分|这一段旋律本身让我愿意再听几秒", "p s a", "LNVR_PRESS LNVR_NIGHT"),
        ("你更容易认出哪种声音属于这部 VR？",
         "音乐盒在远处响着|列车和车厢的底噪|在空教室里能听出空间变化", "s a f", "LNVR_PRESS LNVR_NIGHT LNVR_ACTUAL"),
        ("如果下次想带耳机重玩，你会最想听清哪里？",
         "一个熟悉场景还没被音乐盒声盖住的时候|音乐盒刚在另一个房间出现时|在列车站等一会儿，听两边空间的区别", "h s a", "LNVR_PRESS LNVR_NIGHT LNVR_ACTUAL"),
    )),
    ("memory_puzzles", "书堆、触物与收藏如何留下记忆", (
        ("回想你在游戏里最愿意试第二次的动作，是哪种？",
         "用手拿起玩具并能自己放到另一处|转过学校的一段书柱才看清布局|重开车站的一段，想听上次错过的歌", "i p c", "LNVR_QA LNVR_PRESS LNVR_ACH"),
        ("哪种事让你从只看景物变成真想参与？",
         "有个物件就在手边，能看看它的表面|走过几扇相似的门后，渐渐能认出不同|同一章不光能走完，还能找儿童歌或旅人歌", "i p c", "LNVR_QA LNVR_PRESS LNVR_ACH"),
        ("不好忘掉的是哪段 VR 互动？",
         "自己伸手接触玩具的那一下|从比人高的书堆中看出新的空间|找到了刚好能转动的音乐盒", "i w f", "LNVR_NIGHT LNVR_PRESS LNVR_ACTUAL"),
    )),
    ("memory_replay", "回到独立 VR 本体的几个选择", (
        ("要回《异境回响》再玩一小段，你会优先想去哪？",
         "学校，重新看书摆成的迷宫|车站，重新看乘客和列车长|以前经过音乐盒的地方，专门听旋律", "p o a", "LNVR_PRESS LNVR_NIGHT LNVR_RELEASE"),
        ("如果给玩过平面小小梦魇的人讲这部新故事，你先会讲什么？",
         "我们是在黑暗小六自己的视角里|会坠回像记忆的地方，也有没见过的车站|熟悉的旋律这次真的会引着人往前", "r w s", "LNVR_CN LNVR_NIGHT LNVR_RELEASE LNVR_PRESS"),
        ("再打开这版 PC VR，你最想给自己留点时间做什么？",
         "认真把黑暗小六的几幕故事顺一次|逛过没看全的教室或车站|在熟悉的场景尝试另一种头显视野取舍", "s w i", "LNVR_CN LNVR_PATCH LNVR_PRESS"),
    )),
]


PACKS = [pack(
    "littlenightmaresalteredechoespcvr", "小小梦魇 VR：异境回响", ["steam-2482940"],
    "2026-04-24 公开 Windows SteamVR（Steam 地区时区可见 4 月 23 日），采用 2026-05-26 PC 可关闭兜帽及平滑转身更新。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("独立 VR 剧情和实际物件互动；支持旧首发体验的同槽题。",),
)]
PACKS[0]['sources'] = SOURCES
