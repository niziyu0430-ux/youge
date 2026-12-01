"""Auroch Digital Windows《战锤40K：爆矢枪2》2026 正式版题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("BOLT2_STORE", "Steam 简中 Windows 正式续作",
           "https://store.steampowered.com/app/3115160/Warhammer_40000_Boltgun_2/?l=schinese",
           "official_store", "本体、马鲁姆·凯多、奈拉·维拉思、单人分支、巢都、丛林沼泽、噩兆方舟、导航与自动地图"),
    source("BOLT2_FAQ", "Auroch Digital 本体答疑",
           "https://aurochdigital.com/warhammer-40000-boltgun-2-faq",
           "official_documentation", "两位可用主角的英配、Windows发行和正式更新"),
    source("BOLT2_NEWS", "Auroch Digital 本体实装公告列表",
           "https://steamcommunity.com/app/3115160/allnews/?l=english",
           "official_documentation", "已发新增自动地图、导航指南与无障碍 Undying Mode"),
    source("BOLT2_PATCH", "开发者 2026-11-13 正式补丁",
           "https://steamcommunity.com/games/3115160/announcements/detail/716795632988193493?l=english",
           "official_documentation", "地图图标、Nav Guide 轨迹和制造厂关卡有正式实装记录"),
    source("BOLT2_FIRST", "开发者 2026-10-20 正式补丁",
           "https://steamcommunity.com/games/3115160/announcements/detail/716793092553837682?l=english",
           "official_documentation", "正式章节 Nurgle Nightmare"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("faces", "两位正式可选主角", (
        ("这一回换主角，你先选谁？",
         "留在马鲁姆·凯多的视角，接前篇的感觉|换奈拉·维拉思，体验她的声音和节奏", "s w", "BOLT2_STORE BOLT2_FAQ"),
        ("已经跟凯多走过一段，另一位主角也能用。你怎么排？",
         "先把凯多那段接完|先用奈拉重看同一片世界", "q i", "BOLT2_STORE BOLT2_FAQ"),
        ("两位主角的演出不一样，你选人时先看什么？",
         "哪一位的故事现在最想跟|哪一位的配音和动作更合胃口", "s a", "BOLT2_STORE BOLT2_FAQ"),
    )),
    ("chart", "自动地图和导航已发", (
        ("开自动地图看到绕过的一块区域。你会怎么走？",
         "回去看看刚没认出的那一片|沿已标目标接着走", "w q", "BOLT2_STORE BOLT2_PATCH"),
        ("导航指南显示了方向，你刚进一片新地方。你先做什么？",
         "先顺导航认清主路|先抬头看看这个场景的样子", "y a", "BOLT2_STORE BOLT2_PATCH"),
        ("重新读档，自动地图上有自己的图标和路线。你会怎么接？",
         "先看地图，把现在的位置认清|先看场景地标，自己认一遍", "y w", "BOLT2_PATCH BOLT2_STORE"),
    )),
    ("hive", "游戏里的不同世界和美术尺度", (
        ("到了高耸的巢都，你的视线先往哪儿？",
         "抬头看楼怎样挤在上空|沿眼前一条道找最显眼的标志", "a p", "BOLT2_STORE"),
        ("第一次去沼泽，你会用什么记住路？",
         "先看出水面和绿地的交界|看自动地图，让位置跟画面对上", "a y", "BOLT2_STORE BOLT2_PATCH"),
        ("回想地图页指向两种不同布景，你下一段最想去哪里？",
         "去看看巢都上方的建筑|去没看过的丛林沼泽", "a w", "BOLT2_STORE"),
    )),
    ("ark", "噩兆方舟与其余世界的实际观察", (
        ("走到噩兆方舟的深处，你这次更想留意什么？",
         "看看巨大内部空间是什么样|把这段叙事铺垫接着看", "a s", "BOLT2_STORE"),
        ("一扇门后又是方舟新区域，地图也能看到目标。你先做什么？",
         "先认一眼里面的布景|打开地图确认这段在方舟的哪里", "w y", "BOLT2_STORE BOLT2_PATCH"),
        ("从丛林换到方舟，选一样看最久，你会选什么？",
         "上一幕的自然色调|这一幕机械走廊的空间感", "w a", "BOLT2_STORE"),
    )),
    ("access", "正式设置和不同游玩舒适度", (
        ("第一次看见新增的 Undying Mode，你怎么选？",
         "开它，有空多看几处画面|先用熟悉的玩法，想改再回来", "h t", "BOLT2_NEWS"),
        ("准备再看一段自己喜欢的地图。你会先调什么？",
         "找一个读地图时舒服的显示状态|沿用原设置，让这一段的感觉跟上次一样", "f t", "BOLT2_NEWS BOLT2_STORE"),
        ("拐进一次不熟的地图时，哪项会先留意？",
         "导航和文字能不能一眼看见|角色的声音和画面是不是自己习惯的", "f a", "BOLT2_STORE BOLT2_FAQ"),
    )),
    ("chapter", "本体真实章节和地图信息", (
        ("进了纳垢梦魇章节，路没认全。你先做什么？",
         "开自动地图确认眼前这片|先看周围色彩和环境变化", "y a", "BOLT2_FIRST BOLT2_STORE"),
        ("在制造厂场景看到巨大设备，你更愿意先做什么？",
         "看看厂房构图和尺度|沿游戏标记接上当前任务", "a q", "BOLT2_PATCH BOLT2_STORE"),
        ("一段新章节刚开，还有一处上一章节想回顾。你怎么用今晚？",
         "先看新的环境和开头|先回想刚完成的那段剧情", "w s", "BOLT2_STORE BOLT2_FIRST"),
    )),
    ("subtitles", "官方简中与实际角色配音", (
        ("凯多说了一句新的话，你想先留意什么？",
         "听配音把句子落下去|看中文字幕里用的词", "f p", "BOLT2_STORE BOLT2_FAQ"),
        ("换成奈拉以后，感觉人物不同。你先听哪里？",
         "听她第一次出场的语气|听她在熟悉场景里的普通回应", "r f", "BOLT2_STORE BOLT2_FAQ"),
        ("专心看一段剧情时，你先调整自己的注意力去哪？",
         "看简中字，跟上两人的处境|听角色原声，体会不同的节奏", "s a", "BOLT2_STORE BOLT2_FAQ"),
    )),
    ("pacing", "单人章节分支与关卡体验", (
        ("单人战役走到岔开的段落，你先想做什么？",
         "按现在的剧情方向接着走|记一记另一边，为重玩时留着", "q i", "BOLT2_STORE"),
        ("你开了一段新任务，地图有地方还没看。你先做什么？",
         "先接顺目前的任务|找一块没认出的区域看看", "q w", "BOLT2_STORE BOLT2_PATCH"),
        ("只想在今晚看一处新场景。你会怎么利用手上的进度？",
         "沿导航尽快接到下一段剧情|留在当前场景把布景看够", "y a", "BOLT2_STORE BOLT2_PATCH"),
    )),
    ("voicesmemo", "两主角配音、外观和叙事回顾", (
        ("说起两位主角，你最容易记住什么？",
         "凯多让人想起前一作的声音|奈拉登场给这种复古画面带来的变化", "s a", "BOLT2_STORE BOLT2_FAQ"),
        ("想给朋友讲自己为什么换主角，你最先提什么？",
         "想看看同一世界换个人后的感觉|想听听第二位角色处理事情的语气", "i o", "BOLT2_STORE BOLT2_FAQ"),
        ("玩过两位以后，哪一项更可能让你再开？",
         "回来继续追一位的故事|比较两位在同一处动作的视觉差别", "s f", "BOLT2_STORE BOLT2_FAQ"),
    )),
    ("mapmemo", "回顾自动地图实际用途", (
        ("回想自动地图帮过你的地方，你最喜欢哪种？",
         "一看就明白自己从哪儿绕回来|找到了原先完全没想到的一块区域", "f w", "BOLT2_STORE BOLT2_PATCH"),
        ("刚开始不熟自动地图，之后哪一次最有记忆点？",
         "跟着图把目标标记接清楚了|从一串普通地标慢慢认熟方向", "y w", "BOLT2_STORE BOLT2_PATCH"),
        ("下次开同一关，你会先留意什么？",
         "自动地图里有没有想补看的地方|看看这条路是不是自己记得的样子", "p f", "BOLT2_STORE BOLT2_PATCH"),
    )),
    ("worldmemo", "回顾三个不同世界", (
        ("只留一幅画面作为这一作的印象，你会挑哪处？",
         "高耸的巢都建筑|沼泽里开阔的地貌|噩兆方舟的内部", "a w s", "BOLT2_STORE"),
        ("玩过不同生态后，你想怎么向朋友说？",
         "讲巢都和沼泽看起来差多远|讲怎么从一个故事场景走到另一个", "a s", "BOLT2_STORE"),
        ("想再看一次某处风景，你会按什么选？",
         "找自己最喜欢的复古像素构图|从没走熟的世界找一处", "a w", "BOLT2_STORE"),
    )),
    ("closing", "续作经历和本体重开回顾", (
        ("通完一条单人路线后，你想先做什么？",
         "换个主角再看一遍人物表现|回看还有哪些世界自己没认全", "i c", "BOLT2_STORE BOLT2_PATCH"),
        ("跟人讲这次续作，你会用什么举例？",
         "两位主角各自说话的感觉|新的导航和地图怎样带着自己看世界", "o f", "BOLT2_STORE BOLT2_FAQ BOLT2_PATCH"),
        ("下次只想开一小段时，你最愿意挑什么？",
         "重开自己喜欢的一处复古关卡布景|继续还没走完的剧情分支", "h s", "BOLT2_STORE"),
    )),
]


PACKS = [pack(
    "warhammerboltgun2steam", "战锤40K：爆矢枪2", ["steam-3115160"],
    "2026 年 10 月正式发行的 Steam Windows 第二作，含 11 月正式更新。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("选官方名称、单人分支、角色配音、地图导航、无障碍选项和虚构场景美术。只问人物、剧情与游戏界面，不提供武器操作或袭击流程。",),
)]
PACKS[0]['sources'] = SOURCES
