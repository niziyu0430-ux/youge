from question_authoring import SIGNALS, pack


PREFIX = "PARK464"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中商品页", "https://store.steampowered.com/app/3623330/Parking_Together/?l=schinese", "official_store", "产品中文名、出车衰老、车碰撞即失败、造型不同的地图、双人分工、普通与挑战奖牌。", "Steam Windows 正式版"),
    reference("STOREEN", "Steam 官方英文功能", "https://store.steampowered.com/app/3623330/Parking_Together/?l=english", "official_store", "计时挑战、Steam 排行榜、单人与在线合作。", "Steam Windows 正式版"),
    reference("RELEASE", "ENGAWA 母公司正式版发布资料", "https://prtimes.jp/a/?c=169753&f=d169753-1-a7bc9b34c197c43a71a84f538b96d959.pdf&r=1", "official_documentation", "五区各主题、普通/挑战、四位角色与独特手势、日区时差 9 月 18 日。", "发行资料中明确为商店产品版"),
    reference("SOLO", "官方 v1.1.0 单人和改键公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1818752592119839", "official_documentation", "创建房间勾 Solo Play、所有关卡可单玩、关卡手柄及设置支持改键。", "不保证所有菜单可用手柄"),
    reference("QOL", "官方 v1.0.3 难度选择和结算入口", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1811772772275408", "official_documentation", "选关后的两种难度界面、普通 5-4 结算直达挑战 1-1、1-1 实际开放。", "正式版更新后"),
    reference("LEVELS", "官方 v1.0.2 关卡调整", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1811138915515454", "official_documentation", "4-2 Park of Terror、4-4 PARK HAZARD、5-3 TEARS OF THE PARKING 存在且有自身场景与设置。", "不用补丁已修复的异常出题"),
    reference("DEPOT", "Steam Windows 公版记录", "https://steamdb.info/app/3623330/depots/", "community_reference", "Windows 分发和公版 21219255。", "用于分发记录"),
    reference("ROAD", "Steam 正式图，街道蓝旗", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3623330/0ec532481128079590769c96064486b35f705e6d/ss_0ec532481128079590769c96064486b35f705e6d.1920x1080.jpg", "official_documentation", "街道场景终点以蓝色区域和蓝旗表示。", "具体正式版地图画面"),
    reference("PARK", "Steam 正式图，游乐园", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3623330/ea8b1f856ba48383bed44927eae3f29f41b50dfa/ss_ea8b1f856ba48383bed44927eae3f29f41b50dfa.1920x1080.jpg", "official_documentation", "彩色充气拱门、圆球和玩偶是明确场景物件。", "不推断未显示的物件效果"),
    reference("WATER", "Steam 正式图，水面游乐园", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3623330/b72dd3fa9be33d024088a88007fbeada7b88665c/ss_b72dd3fa9be33d024088a88007fbeada7b88665c.1920x1080.jpg", "official_documentation", "水边游乐园有彩色垫、充气门和上下层布置。", "用场景观察，不猜未显示的规则"),
    reference("SNOW", "Steam 正式图，企鹅雪地", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3623330/87e80195ebabf9399f15a94be3b796685adf6266/ss_87e80195ebabf9399f15a94be3b796685adf6266.1920x1080.jpg", "official_documentation", "企鹅、雪地及远处背景。", "确认雪地实际画面"),
    reference("ICE", "Steam 正式图，雪地石柱和窄台", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3623330/1ffc80a00b5d4d9f41cf90c6f779b700e156d5d8/ss_1ffc80a00b5d4d9f41cf90c6f779b700e156d5d8.1920x1080.jpg", "official_documentation", "雪里石柱、水面和窄平台。", "不假定冰面物理是否改变"),
    reference("LAB", "Steam 正式图，红灯试验场", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3623330/2b97d620b7b422fc7a6e0edd5ac791d82372ece7/ss_2b97d620b7b422fc7a6e0edd5ac791d82372ece7.1920x1080.jpg", "official_documentation", "红灯、玻璃和试验场构图。", "只用于游戏场景的观看和回顾"),
    reference("RUINS", "Steam 正式图，古城遗迹", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3623330/e4cbc80cebcf8e8a8a59a012ef043b8a549f614d/ss_e4cbc80cebcf8e8a8a59a012ef043b8a549f614d.1920x1080.jpg", "official_documentation", "古城里有石像、拱门和石阶。", "成年玩家的虚构关卡图"),
    reference("PLAY", "PC 公开发售当天双人实玩", "https://www.youtube.com/watch?v=7IoUEl_66WY", "firsthand_gameplay", "正式版由早期关卡打起，见两人实际操作与进度；约 1:19:00 是第五区石像遗迹。", "只用正式版录像"),
    reference("ACH", "Steam 题目记录镜像", "https://truesteamachievements.com/game/parking-together/achievements", "community_reference", "首次换角色、首次停车、首次衰老、5/10/15/20 关及各区挑战成就。", "仅用于成就核对，不假设联机混打的达成条件"),
]


SLOTS = [
    ("第一次开局", "在正式版大厅到第一关，先选熟悉环境或配合。", [
        ("进 1-1 前，旁边有人能一起玩。你这次想选哪种开局？", "SOLO QOL STORE",
         [("开单人，先自己认一遍场景", "p"), ("开双人，直接跟朋友分工", "o")]),
        ("房间里能选四个角色。你第一次入场先看什么？", "RELEASE ACH",
         [("看哪套外形顺眼", "a"), ("看哪个角色手势有意思", "o")]),
        ("游戏设置能改键。第一次进蓝旗关卡前，你准备怎么上手？", "SOLO ROAD",
         [("默认按键先玩一遍", "t"), ("先把常用操作换到顺手的位置", "y")]),
    ]),
    ("蓝旗和下一关", "按正常通关、重新熟悉地图、压短时间做取舍。", [
        ("普通 1-1 第一次过了。你接下来想干嘛？", "QOL PLAY ACH",
         [("留在这一关，少失误地再过一次", "t"), ("进下一关，看它换了什么花样", "w")]),
        ("从街道看到蓝旗，终于知道要去哪里。你这次先看什么？", "ROAD STORE",
         [("把终点周围那块蓝色区域认清", "q"), ("先看路上的游戏障碍是什么", "p")]),
        ("普通 5-4 过了，结算有入口直达挑战 1-1。你会点吗？", "QOL STORE",
         [("现在就进，看挑战加了什么", "w"), ("先把普通关里没玩顺的几段重跑", "t")]),
    ]),
    ("角色与分工", "偏独自试错、角色互动或者配合。", [
        ("双人第一次进图，你更想做车里的人还是车外的人？", "STORE PLAY",
         [("待车里，专心管游戏小车", "t"), ("在车外认路，给朋友报位置", "o")]),
        ("房里还有人没准备好。你会拿这点空当干什么？", "RELEASE ACH",
         [("换个角色，试试他独有的手势", "a"), ("跟搭档先说好这局谁在车外", "y")]),
        ("碰一下就失败的设定刚见过。下一局你更愿意怎么开？", "STORE ACH SOLO",
         [("先切单人，自己试明白刚才那段", "p"), ("保持双人，这次换我负责另一边", "o")]),
    ]),
    ("常见卡点", "按独有的失败信号、地点或提示决定下一轮。", [
        ("街道第一次因为小车碰到障碍失败。重来时你先关注什么？", "STORE ROAD ACH",
         [("先认出刚才碰到的是哪个游戏道具", "p"), ("先确定蓝终点还在什么位置", "q")]),
        ("同伴下过车，角色老化时间快到了。下一次你们怎么改？", "STORE PLAY ACH",
         [("先约定什么时候让车外的人回来", "y"), ("你我换分工，看看另一边难在哪", "o")]),
        ("游乐园彩垫和圆球挤在眼前。第一次来你想怎么过这关？", "PARK STORE",
         [("先花一局看看各个障碍怎么摆", "p"), ("先按普通模式的目标去试一遍", "t")]),
    ]),
    ("练习还是进图", "控制、计时和关卡规则的具体取舍。", [
        ("刚能把红车送进蓝旗区，你先练熟还是看看排行？", "STOREEN ROAD",
         [("选同一关再跑，压一压自己的时间", "t"), ("先看排名，给自己定个目标", "k")]),
        ("在关卡里换手柄后，按键还是不熟。你会？", "SOLO",
         [("继续用手柄试一关", "t"), ("先回设置改好按键", "y")]),
        ("游乐园地图普通版会过了。你想先换难度，还是换地图？", "RELEASE PARK STORE",
         [("试这一关的挑战版，找齐奖牌", "c"), ("再开个普通关，看全新场景", "w")]),
    ]),
    ("奖牌和关卡进度", "区分是否冲目标与如何体验。", [
        ("第一次看到选关后的普通和挑战两项。你通常先选哪边？", "QOL STORE",
         [("普通，先弄清这一关本来怎么玩", "p"), ("挑战，想看看多了哪些奖牌和障碍", "c")]),
        ("挑战过关得把奖牌找齐。刚进关时你会先找什么？", "STORE RELEASE",
         [("先认蓝旗在哪，再回头找奖牌", "y"), ("先收眼前的奖牌，边走边找", "c")]),
        ("普通模式过了五关，Steam 记了一次里程碑。你先做什么？", "ACH STOREEN",
         [("看看离下个关数成就还差多少", "k"), ("接着开第六关，看看新主题", "w")]),
    ]),
    ("先看哪一个", "在不同正式地图里认路、留意机关或看画面。", [
        ("游乐园第一次看到彩色拱门，你会先把注意力放哪里？", "PARK WATER",
         [("趁第一次来，多看看玩偶和彩垫", "a"), ("先找哪块是过关路线", "q")]),
        ("到了雪地石柱那段，画面前面只有一块窄台。先看什么？", "ICE SNOW",
         [("先看断开的地方怎么连起来", "p"), ("先看远处还有没有新地形", "w")]),
        ("第一次到满是石像的 5-1。你会先做什么？", "RUINS PLAY",
         [("进图先看看拱门和石像", "a"), ("先确认这关的蓝旗在哪", "q")]),
    ]),
    ("时间怎么用", "围绕虚构倒计时、模式及实际地图的限制。", [
        ("单人跑 1-1，还是比目标慢。下一次你想先做什么？", "SOLO QOL STOREEN",
         [("继续试同一段，把过程练顺", "t"), ("放下计时，先进下一张普通图", "w")]),
        ("为了闯挑战还差一枚奖牌，你想怎么找最后一枚？", "STORE RELEASE",
         [("先把之前走过的区块排掉", "y"), ("去还没仔细看过的角落绕一圈", "w")]),
        ("试验场光线很暗。你刚进去时先留意什么？", "LAB STORE",
         [("先把这段场景的灯光和声音看完", "a"), ("先辨清场景里要经过的区域", "p")]),
    ]),
    ("失败以后怎么想", "回看实际的失手与合作，区分练习、惊喜和人际。", [
        ("第一次小车一碰就整关重来，你更记得哪件事？", "STORE ACH",
         [("画面一下全变样，完全没想到", "a"), ("那时就想立刻再试一次", "t")]),
        ("第一次发现离开小车角色会变老，哪点最有印象？", "STORE ACH",
         [("一边熟悉地图一边还得盯时间", "p"), ("这条规则把两人的分工变得好玩", "o")]),
        ("双人反复卡一段时，最后更让你记住什么？", "STORE PLAY",
         [("你们终于找到彼此能跟上的节奏", "o"), ("你总算把那个难点练过去了", "t")]),
    ]),
    ("场景回顾", "真实画面与目标的记忆，早期主题可换。", [
        ("普通街道那几关，哪样更让你一眼认出这游戏？", "ROAD STORE",
         [("一眼看到蓝旗就想往终点去", "q"), ("明明是条普通街道，进场却这么闹", "a")]),
        ("游乐园关你先想到什么？", "PARK WATER",
         [("玩偶和充气门搭在一块的画面", "a"), ("车进那条彩垫路时你们的反应", "o")]),
        ("试验场哪样给你留下的印象更深？", "LAB STORE",
         [("玻璃后的人影和红灯", "a"), ("第一次认清这么暗的图该往哪去", "p")]),
    ]),
    ("目标回顾", "早期和后期都有可作答的成就和时间记忆。", [
        ("第一次进蓝旗格，哪个瞬间更过瘾？", "ROAD ACH STORE",
         [("总算让第一关记上了通过", "g"), ("此前难过的那段终于顺了", "t")]),
        ("有次按自己的目标明显跑快了，什么让你更想继续？", "STOREEN QOL",
         [("时间结算真的比之前短了", "k"), ("后来才发现有个熟练起来的细节", "t")]),
        ("挑战版第一次找齐奖牌，你更享受前面哪段？", "STORE RELEASE",
         [("从各个地方把奖牌逐枚找出来", "c"), ("最后朝蓝旗去，知道这次能过", "q")]),
    ]),
    ("还记得怎么开的", "以角色、模式与实际主题比较重玩动机。", [
        ("最初看到四个角色和手势，你记住的是哪部分？", "RELEASE ACH",
         [("动作和外形搭在一起挺好笑", "a"), ("大家在关里用手势互相逗乐", "o")]),
        ("玩过单人版后，哪点使你更愿意开下一局？", "SOLO STORE",
         [("自己想多看几眼就多看几眼", "w"), ("没人催，可以把一个卡点试熟", "t")]),
        ("回头想雪地关，你更容易记得哪件事？", "SNOW ICE",
         [("第一眼就看见企鹅站在雪上", "a"), ("看到很窄的石台，开始想怎么过", "p")]),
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
            'interpretation_boundary': "正式 PC 版五区域和模式、角色表情、结算等已开放内容。关卡与停车均为虚构游戏内取舍；初期试玩地图不混用。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.parking-together", "求你快停车！", ["steam-3623330"],
    "ENGAWA GAMES 的《求你快停车！》Parking Together! Steam 2025-09-17 商店发行，Windows 公版 21219255；含 v1.1.0 的单人关卡、手柄与改键。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("单人题以创建房间的 Solo Play 功能及实装关卡为准。",
           "没有把游戏支持合作写成支持本地分屏，也未要求队友使用某种游戏内语音功能。",
           "条件题依据本体正式关卡，靠普通模式、设置及早期场景保留替换。",),
)]
