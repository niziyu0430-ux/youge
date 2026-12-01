"""《孤岛笔记》Windows 正式本体专属题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("ISLAND_STORE", "Steam 简中独立 Windows 本体",
           "https://store.steampowered.com/app/2447680/Island_Notes/?l=schinese",
           "official_store", "游艇、乘客、洞穴、山崖、废弃建筑、进食做饭、种养、好感和普通装扮、渔获及陆地下水探索"),
    source("ISLAND_MAP", "开发者公开发布的群岛更新",
           "https://steamcommunity.com/games/2447680/announcements/detail/688637350502203460?l=schinese",
           "official_release", "群岛与旧图独立，旧存档可用，新图另开，雪山、火山、雨林、真实新增内容"),
    source("ISLAND_NPC", "已发城镇设施选择逻辑",
           "https://steamcommunity.com/games/2447680/announcements/detail/703274683332559497?l=english",
           "official_documentation", "NPC优先使用家里的设施、普通导航和判断玩家家园"),
    source("ISLAND_MOUNT", "已发骑乘跟随菜单说明",
           "https://steamcommunity.com/games/2447680/announcements/detail/713408417186711257?l=english",
           "official_documentation", "骑乘会占一个跟随位置，正式可用的骑乘和提示反馈"),
    source("ISLAND_LATEST", "开发者正式宠物状态修复",
           "https://steamcommunity.com/games/2447680/announcements/detail/677382157060014088?l=english",
           "official_documentation", "骑乘时宠物状态可更新，说明实际本体版本"),
    source("ISLAND_LIGHT", "开发者已发室内照明更新",
           "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1840310314348642",
           "official_documentation", "本体实际有多光源建筑界面与光照效果"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("first", "游艇遇险、单人中同伴与海岛起步", (
        ("游艇出事后，别的乘客也到了岛上。你先做什么？",
         "先找人聊清楚手头有什么|先沿岸看看附近是什么地形", "o w", "ISLAND_STORE"),
        ("刚在岛上落脚，同行的人和适合建屋的空地都在附近。你先去哪里？",
         "找乘客问问近况|转一圈选个落脚点", "o y", "ISLAND_STORE"),
        ("今天只够给营地办一件事。你怎么排？",
         "先种几样手边的作物|先把常待的地方建起来|去看看有哪些人愿意搭手", "g y o", "ISLAND_STORE"),
    )),
    ("home", "布局和 NPC 设施已有行为", (
        ("同伴更常用家里的设施。你准备再盖一处，怎么选？",
         "把大家常用的设施放在家附近|去风景好的位置起一处新据点", "y a", "ISLAND_NPC ISLAND_STORE"),
        ("自己盖的屋子能继续添东西，同伴也会在附近活动。你先改哪处？",
         "先理清从住处到设施的位置|先把这座屋子做成喜欢的样子", "y a", "ISLAND_NPC ISLAND_STORE"),
        ("已经有一个营地，又发现一处不错的落脚点。你怎么做？",
         "把原来常用的地方继续补齐|先到新点试一套不同布局", "g b", "ISLAND_NPC ISLAND_STORE"),
    )),
    ("patchmap", "已发群岛与旧存档并存", (
        ("还留着老岛的进度，开新档才能进群岛。今晚你玩哪个？",
         "接着老岛已有的家园|开群岛，看看岛和岛有什么不同", "q w", "ISLAND_MAP"),
        ("新群岛能看到雪山、火山和雨林。你第一个想留在哪？",
         "去雪山看陌生地貌|在雨林先找一处合适的住处|先绕看火山周边的布景", "w y a", "ISLAND_MAP"),
        ("开新档时仍能选旧地图。你这次会怎么挑？",
         "用旧图把熟悉的营地玩成另一种样子|去群岛从第一座岛重新认路", "i w", "ISLAND_MAP ISLAND_STORE"),
    )),
    ("land", "废弃建筑、洞穴和水里的探索", (
        ("废弃建筑和山脚洞穴都还没看。你决定先去哪里？",
         "去旧建筑看看有用的东西|先探洞，看看里面地形多深", "c w", "ISLAND_STORE"),
        ("陆地采集够用了，旁边有可下去看的水域。你接下来怎么走？",
         "花一点时间去看水下环境|留在陆地，把收来的物品带回营地", "w y", "ISLAND_STORE"),
        ("回营路上经过没走过的崖边，你会停下来吗？",
         "停一会，看崖下有什么|记住这个地方，下次专程来看", "w y", "ISLAND_STORE"),
    )),
    ("partners", "智能同伴、关系和普通装扮", (
        ("同伴自己在营地采集和做饭，你先做什么？",
         "留在附近跟人聊一会|趁有人照顾营地，出去看一段地图", "o w", "ISLAND_STORE ISLAND_NPC"),
        ("好感度能解锁普通装扮。刚解锁一套，你怎么做？",
         "打开角色页看新造型|留着原来的样子，先跟她说话", "a o", "ISLAND_STORE"),
        ("同伴主动来问你在岛上过得怎么样。你会怎么接？",
         "停一会，把这段话听完|先把营地的事办完，再去找对方", "o q", "ISLAND_STORE ISLAND_NPC"),
    )),
    ("routine", "项目种植、渔获和游戏吃饭", (
        ("种下的作物还要等一会，水边也能钓鱼。你会先做什么？",
         "去钓一轮，看看今天有什么渔获|把田边的布局先摆顺", "w y", "ISLAND_STORE"),
        ("刚回营地，包里有采到的东西，又有渔获。你先处理哪边？",
         "先把可以继续种的留好|先把这趟钓到的整理出来", "y c", "ISLAND_STORE"),
        ("天气变了，原本想出门看一处废墟。你怎么重排？",
         "留在家看看地块和物资情况|趁这次体验不一样，先出去看看", "y w", "ISLAND_STORE"),
    )),
    ("pets", "本体孵化、养成与跟随名额", (
        ("得到一枚宠物蛋时，营地还有别的事没办。你先做什么？",
         "给这次孵化和后续培养留时间|把今天的营地事务先收好", "g y", "ISLAND_STORE ISLAND_MAP"),
        ("骑乘会占一个跟随位置，队里已经有几只了。你怎么选？",
         "留着旧的跟随搭配，自己继续跑图|把名额腾给坐骑，体验不同速度", "y i", "ISLAND_MOUNT"),
        ("骑过一趟回营地整理宠物，你先看什么？",
         "翻状态，看看常带的这只现在怎么样|按自己想养的顺序重新选跟随", "f g", "ISLAND_MOUNT ISLAND_LATEST"),
    )),
    ("evening", "按地图、同伴活动与普通玩法取舍", (
        ("洞穴刚看了一半，营地那边有人开始做自己的事。你先做什么？",
         "把这次洞穴探索收尾|回家看看大家都在忙什么", "q o", "ISLAND_STORE ISLAND_NPC"),
        ("想给新营地照明，又有片地还空着。你先弄哪边？",
         "先把屋里补亮，住得舒服些|先整理空地，留出后面的用途", "h y", "ISLAND_LIGHT ISLAND_STORE"),
        ("群岛上一处新地方刚能去，但今天不想走太久。你怎么安排？",
         "留在附近钓鱼和整理宠物|过去看一眼地形，之后再回来", "h w", "ISLAND_MAP ISLAND_STORE"),
    )),
    ("firstmapmemo", "回顾不同版本的群岛或旧岛", (
        ("说到最想带朋友看的地貌，你先挑哪处？",
         "群岛里突出来的雪山|旧地图边走边见到的海边断崖", "a w", "ISLAND_MAP ISLAND_STORE"),
        ("想起第一次从旧岛切到群岛，你最记得什么？",
         "另开档从头安排住处|发现雨林和火山在不同岛上", "i a", "ISLAND_MAP"),
        ("回来翻旧档时，你更容易认出什么？",
         "自己慢慢建大的营地|这张岛的水边和山崖路线", "g w", "ISLAND_MAP ISLAND_STORE"),
    )),
    ("companionmemo", "回顾日常配音和普通相处", (
        ("哪类细节让你更记得岛上的同伴？",
         "自己会在营地走动、使用设施|跟你说话时有自己的声音和口气", "f o", "ISLAND_STORE ISLAND_NPC"),
        ("回想一次回营，什么更容易留下来？",
         "同伴已经做起自己手上的事|原先的营地逐渐有家的样子", "o h", "ISLAND_STORE ISLAND_NPC"),
        ("和别人说到这款的种养日常，你更喜欢举哪件事？",
         "自己照看的田地有了变化|和同伴有一句让自己记住的闲聊", "g o", "ISLAND_STORE"),
    )),
    ("petmemo", "回忆孵化或跟随的具体反馈", (
        ("回想宠物带来的乐趣，你最喜欢哪一个？",
         "从一枚蛋慢慢养到长大|同样的地图坐着它走一遍", "g w", "ISLAND_STORE ISLAND_MAP ISLAND_MOUNT"),
        ("再开游戏时，你最想先见到哪种养成结果？",
         "先看看一直跟着自己的那只|看看这次能孵出怎样的新宠", "o c", "ISLAND_STORE ISLAND_MOUNT"),
        ("过一阵回想它，你最愿意讲哪件事？",
         "一只宠物从入队到陪着自己跑图|换一只坐骑后看到的新地点", "g w", "ISLAND_STORE ISLAND_MOUNT"),
    )),
    ("daymemo", "回顾岛上正篇选择", (
        ("想起游艇遇险之后的那段，你最看重哪种体验？",
         "在一处陌生地方慢慢找到路|和原本不熟的人一起过日子", "w o", "ISLAND_STORE"),
        ("只愿意回去做一件小事，你挑什么？",
         "在懂得怎么走的水边钓一次鱼|回老营地看看房子和菜地", "h g", "ISLAND_STORE"),
        ("把这一趟岛上生活留在回忆里，你会选哪边？",
         "几次去过的洞穴和岛屿|自己搭好的屋子和常见的人", "w h", "ISLAND_STORE ISLAND_MAP"),
    )),
]


PACKS = [pack(
    "islandnotessteam", "孤岛笔记", ["steam-2447680"],
    "KangBaoGame 2025 年发行的 Windows 本体，2026 年 7 月群岛与其后更新已经发布。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("正式版的旧岛和群岛、海岛家园、智能同伴、钓鱼与宠物。选群岛、骑乘等题均可在同题位换回基础场景。",),
)]
PACKS[0]['sources'] = SOURCES
