"""王子斗恶龙 Steam Windows 初作逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'PRINCEFIGHTSDRAGON_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STEAM", "杨君朝 Steam 简中原版",
           "https://store.steampowered.com/app/1892470?l=schinese",
           "2022 年原生简中 Windows；两层王宫/大厅、与大臣和士兵交谈进主线、三个主要地域、西部小镇补给、装备属性、快速进入菜单、地图探索与大地之灵。",
           "Steam App 1892470 正式单人初作"),
    source("PALACE", "开发者王宫上层正式实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1892470/ss_a7df86f68251b903e364593b04edde763b5a147c.1920x1080.jpg?t=1667107750",
           "白块围出卧室，红地毯、臣和王后、下楼标记；国王的开局提示指明一楼左上三个宝箱有装备。",
           "仅用于发布初作的开场场景"),
    source("HALL", "开发者一楼大厅实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1892470/ss_c0e6cc648ae7df4861d6d6e3708e10fd35b4a15d.1920x1080.jpg?t=1667107750",
           "大厅红地毯中央是写着「上」的路口、附近有「兵」；左上蓝色方块围出三宝箱，右上另有标「球」的房间。",
           "正式初作一楼；不推断球可拾取或互动"),
    source("MENU", "开发者泥偶巨人命令实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1892470/ss_cd0b91fe100b5f5ed6441a1cdc33c9afc6c8b874.1920x1080.jpg?t=1667107750",
           "泥偶巨人文字与符号、HP/MP/Lv、战斗/道具/咒文/逃跑四项和光标。",
           "原版虚构菜单"),
    source("SPELL", "开发者泥偶巨人咒文实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1892470/ss_9091df3fd970614492888f4e97c1394701d19e12.1920x1080.jpg?t=1667107750",
           "画面有美拉等咒文，美拉说明为小火球并消耗 8 MP。菜单关联生命和魔力读数；不推断其他咒文效果。",
           "原版虚构面板"),
    source("MAP", "开发者白方块通道实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1892470/ss_8bcb0bcd8ddd457dac9cca7f197c30c7d11c9c0b.1920x1080.jpg?t=1667107750",
           "黑底白墙的横通道与分岔，可见多处「下」字标记，角色以符号显示。",
           "只核可见布局，不假定通道后的结果"),
]


GROUPS = [
    ("palace", "刚到王宫时选择先和谁聊或往哪走", [
        ("royalhint", "国王让你去一楼找三只宝箱。你会立刻下去吗？",
         [("顺红毯下楼，先把箱子找齐", "q"), ("先在王后和大臣那边看一圈", "r")], "PALACE"),
        ("beforeminister", "一开始宫里能找士兵和大臣打听。你先找谁？",
         [("跟大臣说话，看看接下来要做什么", "r"), ("找士兵，听听他们知道的事", "s")], "STEAM"),
        ("firststairs", "王宫里红地毯尽头写着「下」。第一次走到这，你会？",
         [("照标记下楼，看看大厅布局", "navigation_information_review"), ("先看看上层还没走过的小房间", "w")], "PALACE"),
    ]),
    ("hallway", "在大厅走动时给探索设一个先后", [
        ("chestcorner", "下到一楼，左上有蓝方块围出的小房间。你会？",
         [("去那边找国王提的三只箱子", "c"), ("先在大厅绕一圈认路", "w")], "HALL"),
        ("halllabel", "走到大厅红毯，看见楼梯旁的「兵」。先干什么？",
         [("去找一位士兵说话", "r"), ("用「上」字确认怎么回上层", "navigation_information_review")], "HALL"),
        ("ballroom", "大厅右上房间有个「球」字。你接下来怎么走？",
         [("绕去那间看看，记清这个地标", "w"), ("先去左上找开局交代的装备", "q")], "HALL"),
    ]),
    ("townsupplies", "为王子在游戏小镇安排准备次序", [
        ("westfirst", "刚进西部小镇，生命不满，钱只够办一件事。你先做什么？",
         [("先备回血药，把状态留稳", "g"), ("先比防具，看能否换一件", "b")], "STEAM"),
        ("firsthelmet", "镇上头盔和盾都会改王子的属性。你更想先对比哪个？",
         [("先比头盔，查查差在哪些数", "p"), ("先看盾，想试一个没用过的装备位", "i")], "STEAM"),
        ("checkgear", "拿到王宫箱子里的装备，接下来怎么走？",
         [("开菜单，看看王子现在是什么状态", "management_status_review"), ("先往剧情说的下一处走", "q")], "STEAM"),
    ]),
    ("road", "沿架空王国的字符地图选择下一步", [
        ("twodowns", "白块围出的通道有两个「下」字入口。你先去哪个？",
         [("走向近的入口，先看它通哪", "q"), ("沿主路多走一截，先认远的入口", "w")], "MAP"),
        ("emptywalk", "第一次在黑底白墙里找路，你更想怎么试？",
         [("顺着横通道走，看哪里能拐", "w"), ("先认得出标字的位置，再动", "navigation_information_review")], "MAP"),
        ("roadside", "从起始地走向西部小镇，路上有没走过的角落。你会？",
         [("绕过去，看看有没有地图道具", "c"), ("先到西边，把镇里能办的事认清", "q")], "STEAM"),
    ]),
    ("letters", "在实际的回合选单中选下一步", [
        ("claymenu", "第一次遇泥偶巨人，画面出现战斗、咒文、道具、逃跑。你先翻哪页？",
         [("翻咒文，看现在哪些叫得出名字", "p"), ("翻道具，认一下带来的东西", "c")], "MENU"),
        ("healthfirst", "文字战斗菜单刚出来，左上有 HP 和 MP。准备选之前先看哪项？",
         [("看 HP，判断要不要进道具栏", "g"), ("看 MP，决定要不要浏览咒文", "management_status_review")], "MENU"),
        ("escapeorplay", "泥偶巨人的回合只想再试一下。你会？",
         [("选平常熟悉的菜单项，继续一回合", "t"), ("选逃跑，省下时间留给地图", "pace_flexible")], "MENU"),
    ]),
    ("spells", "在虚构咒文的界面和实际消耗间选择", [
        ("littlefire", "「美拉」写着小火球、花 8 MP。你这次怎么选？",
         [("用一次，看看这招的文字反馈", "f"), ("先留着 MP，用熟悉的一项", "pace_flexible")], "SPELL"),
        ("newnames", "开咒文页看见几种名字还不熟。你怎么找要用的？",
         [("逐个挪光标，把下方说明读一遍", "p"), ("认一招以前用过的，先试它", "t")], "SPELL"),
        ("healinginmenu", "王子的 HP 已掉一些。打开菜单，你想先去哪栏？",
         [("看道具，找之前备下的回血药", "g"), ("看咒文，挑自己想试的恢复选项", "i")], "STEAM"),
    ]),
    ("storyroute", "在明确的王国叙事和准备之间停留", [
        ("askrefugees", "一开始听说王子要去救难民。你最想先弄清什么？",
         [("宫里的人为什么让他现在出发", "s"), ("这片王国的起点到底长什么样", "w")], "STEAM"),
        ("earthbless", "故事提到王子的魔力来自大地之灵。你会先做什么？",
         [("跟剧情继续找这股魔力的来路", "s"), ("打开王子菜单，先认现在能用什么", "b")], "STEAM"),
        ("aftertown", "从西部小镇准备往后面走。你会怎么收尾？",
         [("把需要的游戏补给再看一遍", "y"), ("早点动身，继续看龙洞这条线", "s")], "STEAM"),
    ]),
    ("readui", "用不同的显示确认自己的操作", [
        ("menupress", "开着王子的菜单，还没选功能。你先确认什么？",
         [("确认哪项用了才会换一个页面", "p"), ("先试打开再返回，熟悉操作节奏", "t")], "STEAM"),
        ("redrugs", "在大厅看见两条红毯格。接下来你会先看什么？",
         [("找上楼口旁的字，认清楼层方向", "navigation_information_review"), ("找一边的小房间入口，走过去看看", "w")], "HALL"),
        ("casecorner", "咒文光标移到「美拉」，下面弹出说明。你先看哪边？",
         [("读底部，弄清这项做什么", "p"), ("看上面的现有 MP，还够不够", "management_status_review")], "SPELL"),
    ]),
    ("rememberpalace", "回想最能把自己带回初作的画面", [
        ("mapmemory", "想起第一座王宫，你先想到什么？",
         [("黑背景上特别显眼的红毯", "a"), ("用一个「臣」字就标出宫里的人", "r")], "PALACE"),
        ("treasurememory", "回想一楼的三只装备箱，哪点有印象？",
         [("蓝色方块围着三只箱子", "a"), ("到一楼就知道下一步该找什么", "navigation_information_review")], "HALL"),
        ("crossmemory", "白块通道里有好几个「下」。你最记得什么？",
         [("第一次沿着标字把路认出来", "w"), ("用寥寥几个字就能搭成一张地图", "a")], "MAP"),
    ]),
    ("rememberpeople", "回想王宫、角色和剧情留下的东西", [
        ("fatherword", "国王第一次跟王子说起长大出发，你记得哪点？",
         [("故事里这一趟终于要开始了", "s"), ("他先提醒要把装备带好", "r")], "PALACE"),
        ("earthmemory", "回想大地之灵给王子力量，你更惦记什么？",
         [("王子为什么愿意用它帮助别人", "r"), ("第一次在菜单能选咒文时的感觉", "i")], "STEAM"),
        ("westmemory", "想起西部小镇，什么更容易记住？",
         [("冒险里有一个可以整备的地方", "h"), ("在那里挑过的一件护具或道具", "c")], "STEAM"),
    ]),
    ("remembermenu", "回想虚构回合菜单教会自己的东西", [
        ("gianttext", "想起第一回看到「泥偶巨人」，哪点更明显？",
         [("一个词和一个符号就能辨认敌人", "a"), ("从四个菜单项找到了自己想做的事", "p")], "MENU"),
        ("firemeter", "第一次试过「美拉」，你更记得什么？",
         [("咒文说明和小火球这个名字", "a"), ("发动后知道 MP 到底怎么变", "f")], "SPELL"),
        ("firststatus", "看见 HP、MP、Lv 都在左上时，你更在意什么？",
         [("还能用多少生命、魔力", "management_status_review"), ("王子的等级比之前长了多少", "g")], "MENU"),
    ]),
    ("rememberroad", "回顾愿意继续这次旅程的原因", [
        ("roadchange", "从王宫走到大陆别处，哪种变化最想再看？",
         [("换地图后，入口和角落的排法", "w"), ("在每处遇到的人说了什么", "r")], "STEAM"),
        ("smallfound", "绕开通道找到一件游戏道具时，哪点最让你开心？",
         [("多走一趟真找到可拿的东西", "c"), ("自己终于摸懂这段路该怎么走", "p")], "STEAM"),
        ("dragoncause", "回想这位王子去龙洞的缘由，你最想再体验哪段？",
         [("开场知道他为什么出发的那段", "s"), ("开始接触新咒文和装备时的变化", "g")], "STEAM"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'PRINCEFIGHTSDRAGONS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'PRINCEFIGHTSDRAGON_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只核 Steam App 1892470 初作，不用《王子斗恶龙2》、任何《勇者斗恶龙》作品或同名桌游的机制，也不涉及安装或安全设置。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="princefightsdragonsteam", title="王子斗恶龙(The prince fights the Dragon)", game_ids=["steam-1892470"],
    scope="杨君朝 2022 年发布的 Windows 原生简中第一作，覆盖字符王宫、楼层、早期装备、西部小镇、道具面板和虚构咒文。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "标有「下」的路口和一楼游戏宝箱均按发行商实机。只引用画面明示的 MP 消耗或菜单名，不推断其他咒文强度、包内物品和后期地图流程。",
        "每题位至少有王宫、大厅、角色或常规菜单等低进度替换。",
    ],
    modes=[dict(id='default', label="王子斗恶龙(The prince fights the Dragon) · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
