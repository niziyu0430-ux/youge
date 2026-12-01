from question_authoring import SIGNALS, pack


PREFIX = "ALK485"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "Bad Minions 简中正式 Windows 游戏页", "https://store.steampowered.com/app/521620/Alchemist_Adventure/?l=schinese", "official_store", "官方简中，米娅、飞行矮人、伊苏尔、四元素虚构叙事、存档点及地形谜题。", "不包含任何真实物料组合或制作工艺。"),
    reference("version", "Steam 正式 Windows 分支", "https://steamdb.info/app/521620/depots/", "community_reference", "正式 Build 7904449、Windows 和 2021-06-10。", "不混序章。"),
    reference("start", "Bad Minions 发售与教学公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4093189984238319621", "official_documentation", "本体正式发售与首段探索。", "仅本体。"),
    reference("oasis", "Bad Minions 绿洲更新说明", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4093189984239669077", "official_documentation", "开场新瓶教学、改键书、Baboo/Jojo、沙漠六塔和可选内容。", "只问仪式机关、脚本支线和界面。"),
    reference("return", "Bad Minions 回到伊苏尔更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4020014731795119345", "official_documentation", "森林地图、Pepe 商店、米娅书页记忆、新游戏＋、迷宫赛与小地图中显示收集。", "不依赖活动或远程联机。"),
    reference("sandy", "Bad Minions 沙漠系统更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4032392655064172784", "official_documentation", "主书和快捷菜单有编号记忆，摔罐小游戏、Baboo 迷宫赛，Papi 有技能重置。", "不采用精确时间数值。"),
    reference("ui", "Bad Minions 1.210630 提示", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4032392655087189987", "official_documentation", "药瓶可在本体菜单用鼠标选择，字幕颜色可调。", "只写角色可见菜单。"),
    reference("skill", "Bad Minions 1.210812 提示", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4516534149055584319", "official_documentation", "书里的回忆、地图和游戏道具。", "现正式版已经修复，题面无旧问题。"),
    reference("prologue", "Bad Minions 独立序章公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4074045244022828517", "official_documentation", "免费试玩序章另发 App 1433100。", "不用序章身份替代本体。"),
    reference("help", "Bad Minions 在 Steam 的开发者答复", "https://steamcommunity.com/app/521620/discussions/0/4907188445908764602/", "official_documentation", "飞行矮人是单独可控制角色、能操作虚构元素。", "仅取共同功能，正式版以商店为准。"),
    reference("game", "正式 Windows 发售实机", "https://www.youtube.com/watch?v=in2DIEqfyHU", "firsthand_gameplay", "米娅、飞行矮人、游戏书、炼金菜单和早期探索。", "不从别的平台移植规则。"),
    reference("loot", "玩家实玩收藏索引（跨平台共同项目）", "https://www.trueachievements.com/game/Alchemist-Adventure/walkthrough/4", "firsthand_gameplay", "农场存档营地、远征笔记、井边屋子女神资料、地城和记忆。", "只选 Steam 正式说明能交叉支持的可见内容。"),
    reference("hint", "Steam 实机基础界面图解", "https://steamcommunity.com/sharedfiles/filedetails/?id=2187624996", "firsthand_gameplay", "书中的瓶子、图鉴和门前元素符号。", "早期素材只取后续官方补丁仍支持的界面和机制。"),
]


SLOTS = [
    ("开场优先认哪样", "用早期确有的游戏书、陌生环境、飞行伙伴。", [
        ("米娅醒来，一旁有只不会说话的飞行矮人。你先看哪边？", "store game help",
         [("跟着它，看看它会去哪", "o"), ("看看身边的遗迹，先认路", "w")]),
        ("拿到第一个新瓶后，教学提示出来了。你先干什么？", "oasis hint game",
         [("把提示从头看一遍", "t"), ("先点开书，看看自己能换哪格", "i")]),
        ("走进农场时，前方有第一个能存档的营地。你会怎么走？", "loot store",
         [("先到营地存下", "y"), ("先看看农场近处还有什么", "w")]),
    ]),
    ("游戏里的元素图案", "只用屏幕上的虚构符号和对图面作判断。", [
        ("一扇门边画着元素图案。你会先动游戏书还是再看看？", "hint store",
         [("先把图案跟书上的符号对起来", "p"), ("先顺着门边探探还有没有别的提示", "w")]),
        ("伊苏尔有道湖面机关，能用虚构元素改变水位。你先往哪看？", "store",
         [("先观察水面和岸上的变化", "p"), ("先沿岸找别的路过去", "w")]),
        ("沙漠六塔里，你先选哪种玩法？", "oasis store",
         [("先走到一座塔里，试第一个符号谜题", "i"), ("先看看附近还有哪座塔和任务", "w")]),
    ]),
    ("把想用的瓶子放哪", "只涉及虚构系统整理与状态界面。", [
        ("书里能换选择的瓶子，你会怎么整理这页？", "ui hint",
         [("先留一格给常用的，再换一格试", "y"), ("重新选瓶子，看看布局顺不顺手", "i")]),
        ("快捷页记住了几组游戏里的配法。你准备做什么？", "sandy hint",
         [("给常用的记住编号，好找", "y"), ("换掉自己不常用的那组试试", "i")]),
        ("已经有一个适用于眼前谜题的选项，你还在书页里。你怎么处理？", "hint ui",
         [("关书，按现成的一组先去试", "f"), ("先看下一格有没有想留着的东西", "b")]),
    ]),
    ("小伙伴做得到什么", "同时保留单人即时选择和同屏变化。", [
        ("米娅要忙门前谜题，飞行矮人也能单独操作。你先玩哪个？", "store help game",
         [("先切到矮人，看看它能发现啥", "i"), ("留在米娅这边继续研究这门", "p")]),
        ("看到一处可以收集的点，你现在更想怎么去？", "store game",
         [("切到飞行矮人，去看一眼", "w"), ("先用米娅把这边的路走熟", "t")]),
        ("两个人同屏时，地上资源还没收完，谜题也在眼前。你想怎么走？", "store help",
         [("一个看谜题，一个收资源", "y"), ("先一起收一圈，再看谜题", "o")]),
    ]),
    ("到店还是去看路", "用伊苏尔实际存在的商店、地图和道具判断。", [
        ("第一次遇到佩佩，附近还可以继续探索。你先做什么？", "return store loot",
         [("先聊聊，看看他那里有什么", "o"), ("先沿路走，认识伊苏尔这一段", "w")]),
        ("佩佩商店可以看到没用过的道具。你计划怎么挑？", "return",
         [("看看种类，选自己最想试的一件", "i"), ("先留住手头资源，之后再买", "q")]),
        ("森林地图刚拿到，有些图上的东西你还没碰过。你会怎么逛？", "return skill",
         [("按照地图重新排一下路线", "y"), ("先往没走过的地方转一小段", "w")]),
    ]),
    ("把纪念内容带走", "让找笔记和载入回忆成为真实选择。", [
        ("农场营地边能找到远征笔记。你怎么安排？", "loot store",
         [("先看这份笔记的内容", "p"), ("先去解决接下来的谜题", "g")]),
        ("书里多了一段米娅的记忆。你打算什么时候打开？", "return skill store",
         [("趁前后还记得，现在就看", "s"), ("先留着，过完这一段一起补", "y")]),
        ("绕到伊苏尔的井边，附近可以进屋翻资料。你会停吗？", "loot store",
         [("进去看看有没有旧日记录", "c"), ("留在原路，接着看米娅的事", "s")]),
    ]),
    ("同一趟要不要分心", "具体到真实小地图和沙漠可选活动。", [
        ("小地图上还有一个炼金球没收。你会什么时候去？", "return",
         [("先折回去试着找它", "c"), ("先继续前面的路，有空再补", "g")]),
        ("Baboo 那边能进迷宫赛，当前还有事没做完。怎么安排？", "oasis return sandy",
         [("去试一趟，看看迷宫怎么跑", "i"), ("先把当前的小目标完成", "q")]),
        ("沙漠出现摔罐小游戏，旁边还有塔。你这趟选哪边？", "oasis sandy",
         [("先试试小游戏能拿几分", "k"), ("看塔里的元素谜题怎么做", "p")]),
    ]),
    ("准备继续玩一趟", "衡量本体早期按键、营地安排和通关后功能。", [
        ("开玩之前，主菜单的书里能改键。你先怎么做？", "oasis game",
         [("把常用按键改顺手再出门", "y"), ("先用默认键玩完入门", "t")]),
        ("下一片区域的营地可能更少，你手边正好有营地。你先做什么？", "store loot",
         [("停在营地把进度存下", "y"), ("先探一点路，再回来停", "w")]),
        ("一周目已经走完，菜单开放了新游戏＋。你想怎么接下来玩？", "return",
         [("开新游戏＋，带着原来的物件再玩", "g"), ("先停在这一趟，留时间想想故事", "s")]),
    ]),
    ("你先记得哪个人", "故事和非玩家的真实角色特征不需要通关。", [
        ("回忆米娅醒来时，你先想起来的是哪件事？", "store game",
         [("看见飞行矮人在旁边", "o"), ("自己怎么会出现在不认识的地方", "p")]),
        ("回想你为什么一路往伊苏尔深处走，哪点更抓得住你？", "store return",
         [("米娅想重新见到家人", "o"), ("这个地方为什么会让她想起过去", "s")]),
        ("说起佩佩，你会先想到什么？", "return loot oasis",
         [("商店里能慢慢翻不同道具", "c"), ("碰面时又有一件想请米娅帮的事", "o")]),
    ]),
    ("把书里什么记得牢", "用先期界面和收藏形成不同体验。", [
        ("回忆第一次打开米娅的书，什么最有意思？", "oasis ui hint",
         [("试选别的瓶子，看界面怎么变", "i"), ("找出哪些符号对应眼前的门", "p")]),
        ("你最愿意再读哪种伊苏尔的旧记录？", "loot store skill",
         [("农场营地附近看到的远征笔记", "w"), ("记进书里的一段米娅旧事", "s")]),
        ("回想小地图最让你受用的是什么？", "return store",
         [("没收的炼金球会显示在上面", "c"), ("很久没回森林时还能看清路线", "y")]),
    ]),
    ("印象最深的地方", "使用早期、其他区域或晚期的非危险视觉。", [
        ("回想从陌生的开场处走出来，脑子里先是哪个地方？", "store oasis loot",
         [("刚醒来时认不出的那处遗迹", "a"), ("后来能在农场营地停一下", "h")]),
        ("谈起沙漠，你更愿意重玩哪部分？", "oasis sandy",
         [("进一座塔看看元素谜题", "p"), ("回去找 Baboo 或乔乔玩小游戏", "f")]),
        ("同屏或单人都可操作矮人。你最记得用它做什么？", "store game",
         [("飞去看看陌生地形", "w"), ("去收几件刚才看漏的东西", "c")]),
    ]),
    ("想再玩一次的理由", "对照游戏前期和后来特色，保留什么有意义。", [
        ("最早在遗迹解决一道元素门后，你更想接着做什么？", "store hint",
         [("沿下去看看伊苏尔剩下哪些地方", "w"), ("记住刚才的符号，想再试一题", "p")]),
        ("回到已经去过的农场或森林，你最常为了什么？", "return loot",
         [("补之前放过没拿的东西", "c"), ("再看看这些地方的布景", "a")]),
        ("结尾之后，什么更让你想回来？", "return store",
         [("带着原来的收获去新一周目", "g"), ("把还没读完的记忆翻出来", "s")]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': "游戏玩法只以书页、虚构魔法元素符号、飞行矮人、道具、地形画面和故事表现出题。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.alchemist-adventure", "炼金术师大冒险", ["steam-521620"],
    "Bad Minions 的 Steam 原生 Windows《炼金术师大冒险》（App 521620，2021-06-10，public Build 7904449），使用官方简中名称与本体地图。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("早期未知地域、营地和单人基础操作为晚段沙漠和同屏选做的替换。",
           "本体独立于免费序章 App 1433100。默认分支有经过更新的森林地图、沙漠和新游戏＋，不使用预览机制。",),
)]
