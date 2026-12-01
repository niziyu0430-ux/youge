"""William at Oxford 的《VR重返二战战场》SteamVR Windows 独立本体专属题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("WWIIMUSE_STORE", "Windows SteamVR 本体的简中商店与展览范围",
           "https://store.steampowered.com/app/1493070/VR_World_War_II_battlefield_experience/?l=schinese",
           "official_store", "玻璃展柜、博物馆人物和模型，点选模型触发历史布景、1939–1945，SteamVR 和单人"),
    source("WWIIMUSE_SUPPORT", "Steam 简中产品支持",
           "https://help.steampowered.com/zh-cn/wizard/HelpWithGameTechnicalIssue?appid=1493070",
           "official_product", "William at Oxford、Windows、定位控制器、单人"),
    source("WWIIMUSE_GALLERY", "灰墙展柜与挂画",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1493070/ss_41e6e4c2cc50a5c44a7c745dbadc013c0a1de3c0.1920x1080.jpg",
           "official_product", "墙面有独立挂画，展柜中舰船模型，绿色视线交点，远处另一展件和展图"),
    source("WWIIMUSE_SHIP", "单个舰船展柜",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1493070/ss_f5dc76236358d8712425be4d7faf2b608610e069.1920x1080.jpg",
           "official_product", "玻璃、白色展台、展览照明、斜摆的舰船模型和墙上对应画面"),
    source("WWIIMUSE_DECK", "甲板与海平线画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1493070/ss_7ad321837f0ac4b525e42c57c6d8b88c6230a298.1920x1080.jpg",
           "official_product", "船上视角、木色甲板与白色标记，远处海面船只和清蓝天空"),
    source("WWIIMUSE_HARBOR", "船边起重钩与水上布景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1493070/ss_3282f0a6130076332f8e0958acb7a7132a9bf2d6.1920x1080.jpg",
           "official_product", "上方吊钩、船身、天空、空间距离与海港的船间视角"),
    source("WWIIMUSE_HILLS", "橙色山地和天空",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1493070/ss_ac74324c8355e57c25ed1b522e97609fba1364b9.1920x1080.jpg",
           "official_product", "低矮山坡、开阔天空和飞机剪影，仅用观看画面"),
    source("WWIIMUSE_YARD", "仓场地面与远山画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1493070/ss_167fe47a336907b372a9ff6b9b6484367b5cc0b2.1920x1080.jpg",
           "official_product", "堆放的木材、绿箱、云光和山脊，历史背景布景"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("cases", "在最初的玻璃展柜如何开启", (
        ("站在展厅，玻璃里是舰船模型，墙上是对应的画。你先看哪样？",
         "凑近看看模型上的小细节|先看挂画，弄清它展示的场景", "a s", "WWIIMUSE_STORE WWIIMUSE_GALLERY WWIIMUSE_SHIP"),
        ("展柜间摆着几个不同模型。你怎么决定先点哪一个？",
         "选自己熟悉的展件|选隔着玻璃还看不明白的那个", "s w", "WWIIMUSE_STORE WWIIMUSE_GALLERY"),
        ("第一次逛到展台前，你想怎样开始？",
         "先绕看灰墙和几个玻璃展柜|点一个模型，先体验切换后的场景", "h w", "WWIIMUSE_STORE WWIIMUSE_GALLERY"),
    )),
    ("spot", "利用实际绿色指点在玻璃隔面确认展件", (
        ("手柄的绿点落在展柜上。点下之前你想先确认什么？",
         "确认点着的是想看的模型|先对照这个柜上方的挂画", "f p", "WWIIMUSE_GALLERY WWIIMUSE_SHIP WWIIMUSE_STORE"),
        ("舰船在柜里斜摆，墙上的画又是另一角度。你怎么比较？",
         "先看展柜里的船头到船尾|抬头看画里的船和周围景物", "p a", "WWIIMUSE_SHIP"),
        ("两个展柜挨着，想依次体验。你怎么排？",
         "照展柜摆放的顺序慢慢看|先点画面最吸引你的那个", "y a", "WWIIMUSE_GALLERY WWIIMUSE_STORE"),
    )),
    ("switch", "由参观切换到真实布景的注意顺序", (
        ("点完模型，眼前从安静展柜变成一整片历史场景。你先做什么？",
         "先看一圈，认出刚才的小模型对应哪处|先看场景里展柜根本没显示的细节", "p w", "WWIIMUSE_STORE WWIIMUSE_GALLERY WWIIMUSE_DECK"),
        ("从展厅变到开阔海面，你头一眼会看哪里？",
         "看脚边离海有多远|看地平线和远处缩小的几艘船", "f w", "WWIIMUSE_STORE WWIIMUSE_DECK"),
        ("还想再看一个模型对应的场景，你会选什么？",
         "挑和刚才地貌差异最大的一处|再选个自己喜欢的同类展件", "w a", "WWIIMUSE_STORE WWIIMUSE_GALLERY WWIIMUSE_DECK WWIIMUSE_HILLS"),
    )),
    ("water", "真实海面、甲板与画面构图", (
        ("站在有白色标记的甲板上，你想把头转向哪边？",
         "沿甲板看近处的线条|往远海看船影排到了哪里", "a w", "WWIIMUSE_DECK"),
        ("海面那一段还没看够，短时间内只想留意一样。你选什么？",
         "甲板上看海的高度和尺度|远处天空和水面的交界", "f a", "WWIIMUSE_DECK"),
        ("在船边看到头顶吊钩和远处的船。你先追哪个细节？",
         "抬头看吊钩在自己头顶什么位置|看船之间留出的空间有多宽", "p w", "WWIIMUSE_HARBOR"),
    )),
    ("hills", "真实山地景物及头显中的上下选择", (
        ("橙色山坡上方出现几架飞机的剪影。你会怎么看？",
         "跟着剪影抬头看一会|继续看光落在山坡上的颜色", "w a", "WWIIMUSE_HILLS"),
        ("切到山地，只剩一点时间。你会先观察什么？",
         "近处的山脊和坡面|先看天空，把整块山地放进视野", "p a", "WWIIMUSE_HILLS"),
        ("同一次参观见过海面和山地，你想怎样接下去？",
         "回想两处的光线怎么变|继续点第三个不同布景的展件", "a w", "WWIIMUSE_STORE WWIIMUSE_DECK WWIIMUSE_HILLS"),
    )),
    ("yard", "仓场物件、远山和光照", (
        ("仓场一边堆着木材，远处有山。你先看哪里？",
         "低头找近处几个物件的摆法|抬头看云光和山脊", "p a", "WWIIMUSE_YARD"),
        ("仓场里有个大绿箱，旁边是开阔地。你检查什么？",
         "看看绿箱和近处物件的比例|看看围墙外面的景物", "p w", "WWIIMUSE_YARD"),
        ("从展台切到仓场后，你想先找一处对照。看什么？",
         "找能和展图呼应的景物|看展亭里完全看不到的远山", "p w", "WWIIMUSE_GALLERY WWIIMUSE_YARD"),
    )),
    ("compare", "回访不同类型的展件和观看尺度", (
        ("刚看完舰船的场景，再遇到同一模型。你会怎么逛？",
         "围着展柜看刚刚没认出的部分|先去另一幅不同场景的展画前", "p w", "WWIIMUSE_GALLERY WWIIMUSE_SHIP WWIIMUSE_STORE"),
        ("有人只来得及看一个展柜，请你挑。你带他看什么？",
         "先看舰船模型和上方画怎样对应|直接选个能看出强烈尺度变化的展件", "p f", "WWIIMUSE_GALLERY WWIIMUSE_STORE WWIIMUSE_DECK"),
        ("一抬头，两幅画一个是海面，一个是陆地。你先比较什么？",
         "两幅画怎样用灯让注意力集中|两种布景有什么不同的空间感", "a f", "WWIIMUSE_GALLERY WWIIMUSE_DECK WWIIMUSE_YARD"),
    )),
    ("pace", "第一人称参观和已经存在的场景切换", (
        ("只用一小段时间戴头显，你怎么安排？",
         "安静看完一排模型|点开一个展件，停在展开的景里多看会", "h w", "WWIIMUSE_STORE WWIIMUSE_GALLERY"),
        ("展厅看久了想换个节奏。你会先做什么？",
         "站在展台前多观察两个角度|点模型去一处更开阔的场景", "a w", "WWIIMUSE_STORE WWIIMUSE_SHIP WWIIMUSE_DECK"),
        ("已经看过一处海景，不打算每个都点。你会怎样收尾？",
         "留一会，看完刚才顾不上看的挂画|最后挑一个山地或仓场布景", "h w", "WWIIMUSE_STORE WWIIMUSE_GALLERY WWIIMUSE_HILLS WWIIMUSE_YARD"),
    )),
    ("objects", "回顾真实展台与大小尺度", (
        ("想起博物馆里的模型，你最记得哪处？",
         "玻璃反光里仍看得见船身轮廓|模型上方的大幅展画把空间拉开", "a f", "WWIIMUSE_GALLERY WWIIMUSE_SHIP"),
        ("跟人讲这款 VR 展览，你先提哪一瞬？",
         "隔着玻璃看一艘小船|点了模型后站在展开的大场景里", "a f", "WWIIMUSE_STORE WWIIMUSE_GALLERY WWIIMUSE_DECK"),
        ("关掉头显后还记得一处摆放，你会说哪边？",
         "在白色底座上斜放的船|远处另一幅画旁边的独立展柜", "a w", "WWIIMUSE_GALLERY WWIIMUSE_SHIP"),
    )),
    ("space", "回顾海和山的视觉差异", (
        ("两处场景里，你最容易记起哪个远景？",
         "从甲板望出去的海平线|山坡和飞机剪影叠在一起", "w a", "WWIIMUSE_DECK WWIIMUSE_HILLS"),
        ("聊到水上那一段，你最想描述什么？",
         "近处甲板到远处船影的落差|仰头看吊钩和蓝天的视角", "f a", "WWIIMUSE_DECK WWIIMUSE_HARBOR"),
        ("如果要再看一次仓场，你最期待什么？",
         "阳光从云里照到远山|近处木材和绿箱把尺度衬出来", "a p", "WWIIMUSE_YARD"),
    )),
    ("era", "回忆历史呈现的形式和时期", (
        ("想了解它选的 1939 到 1945，你对哪种呈现更有印象？",
         "几种历史地点的美术复原|同一展件从模型到第一人称的转场", "s f", "WWIIMUSE_STORE WWIIMUSE_GALLERY WWIIMUSE_DECK"),
        ("回想第一次参观时，哪一环帮你记住展厅？",
         "墙上的画先给出场景印象|真实大小的布景接着把画展开", "a f", "WWIIMUSE_STORE WWIIMUSE_GALLERY"),
        ("有人问你为什么会停在某处，你会先说什么？",
         "对那个时期的东西本来就好奇|那处实机景物刚好让我想多看会", "s a", "WWIIMUSE_STORE WWIIMUSE_GALLERY WWIIMUSE_YARD"),
    )),
    ("last", "回顾一次有限时间的真实选择", (
        ("下次只重开一处，你最想回哪里？",
         "回展厅贴近看看模型做工|回海上看贴着水的几艘船|回山地看光和天空比例", "a w f", "WWIIMUSE_GALLERY WWIIMUSE_DECK WWIIMUSE_HILLS"),
        ("一次参观结束，你最想记住哪件小事？",
         "哪幅挂画对应刚才去过的场景|进到场景后，哪个尺度最出乎预料", "p f", "WWIIMUSE_STORE WWIIMUSE_SHIP WWIIMUSE_DECK"),
        ("如果带别人来，你最希望他先体验什么？",
         "不点就能看清楚的展柜|挑一个模型后出现的第一人称布景", "h w", "WWIIMUSE_STORE WWIIMUSE_GALLERY"),
    )),
]


PACKS = [pack(
    "ww2vrbattlefieldexperiencesteam", "VR重返二战战场", ["steam-1493070"],
    "2020 年 12 月公开发行的 Windows SteamVR PC 本体",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("取实际出现的展柜、展画、点选模型切到历史布景、海面、山地和仓场的视觉体验。无武器操作、军事战术或真实事件复现步骤。游戏场景只作史题展示。",),
)]
PACKS[0]['sources'] = SOURCES
