from question_authoring import SIGNALS, pack


PREFIX = "KURO2CLE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam｜英雄传说 黎之轨迹Ⅱ -绯红原罪-", "https://store.steampowered.com/app/2113920/?l=schinese", "official_store", "Windows、开发商、发行商、官方语言和 Steam 发行日。", "2113920"),
    reference("REL", "云豹娱乐｜黎之轨迹Ⅱ Steam 公告", "https://www.cloudedleopardent.com/zh-hant/news/88/", "official_documentation", "2023-01-26 东亚发行、标题和版本。", "Steam PC 繁中/韩文"),
    reference("STORY", "云豹娱乐｜黎之轨迹Ⅱ故事和港都", "https://www.cloudedleopardent.com/game/kuro2/zh/story/", "official_documentation", "伊帝斯、万事屋、梅瑟达姆及出场人物。", "本篇剧情"),
    reference("SELECT", "云豹娱乐｜黎之轨迹Ⅱ章节选择", "https://www.cloudedleopardent.com/game/kuro2/zh/system/", "official_documentation", "多队伍分头行动，选择先走 A 或 B，选中章完成后另一章自动开始。", "本篇菜单"),
    reference("GARTEN", "云豹娱乐｜黎之轨迹Ⅱ童话庭园", "https://www.cloudedleopardent.com/game/kuro2/zh/system/marchen.html", "official_documentation", "虚构庭园、路线、晶片代币、梅亚解析祕仪方块、装备和回路。", "本篇虚构庭园菜单"),
    reference("GAMES", "云豹娱乐｜黎之轨迹Ⅱ小游戏", "https://www.cloudedleopardent.com/game/kuro2/zh/system/minigame.html", "official_documentation", "七耀之心四人牌局、屏幕操作 FIO 回收气球。", "本篇小游戏"),
    reference("LINK", "云豹娱乐｜黎之轨迹Ⅱ连结事件", "https://www.cloudedleopardent.com/game/kuro2/zh/system/connect.html", "official_documentation", "单人连结和本作增加的双人事件。", "按章节可用人物出题"),
    reference("PLAY", "轨迹系列 Cafe｜黎之轨迹Ⅱ繁中实玩分章", "https://trails-game.com/walkthrough/kuro2-walkthrough/", "firsthand_gameplay", "序章河畔、白鲸亭、幕前庭园、侧篇、戏院、礼物、钓鱼与七耀之心。", "写明确可达时间和原版名称"),
    reference("NOTE", "轨迹系列 Cafe｜黎之轨迹Ⅱ实玩笔记", "https://trails-game.com/walkthrough/kuro2-notes/", "firsthand_gameplay", "本作食谱、钓鱼、书籍、礼物和电影册子。", "用于核名称和领取方式"),
    reference("BUILD", "SteamDB｜2113920 Windows public", "https://steamdb.info/app/2113920/depots/", "community_reference", "Windows 公共分支 16257954。", "版本识别"),
]


SLOTS = [
    ("先走哪个章节", "第一部支线 A 港都和 B 代理万事屋，两章同轮必做。", [
        ("第一部能先选港都篇，也能先选代理万事屋。你先开哪边？", "SELECT PLAY",
         [("去梅瑟达姆，看看范恩那组遇到什么", "w"), ("留在首都，看代理的人怎么接手", "r")]),
        ("序幕准备离开伊帝斯河畔，你还有一点空闲。先做什么？", "PLAY NOTE",
         [("再钓一杆，看看这片水还能出什么", "c"), ("接着跟现在的主线走", "q")]),
        ("开场在伊帝斯旧市街，你先跑目标还是多聊几句？", "STORY PLAY",
         [("顺着正在调查的事去找人", "q"), ("多问问各家店和熟人的近况", "o")]),
    ]),
    ("庭园第一轮", "幕前已开放；白鲸亭、区域选择和结算分别有证。", [
        ("童话庭园第一层能选下一片区域。你怎么挑？", "GARTEN PLAY",
         [("进没探索过、还没认过的地方", "w"), ("先挑能补上当前笔记的区域", "c")]),
        ("梅瑟达姆白鲸亭能重新进庭园。你这趟准备做什么？", "GARTEN PLAY",
         [("回熟悉那层，刷到这一层的奖励", "k"), ("先回到港都街上，沿着店和委托走", "w")]),
        ("庭园终端能调整队伍。你打算下一轮带谁？", "GARTEN PLAY",
         [("先带自己用顺的那几位", "b"), ("换几位主线里不常一块儿的人", "i")]),
    ]),
    ("晶片代币与探测", "官方祕仪方块、公路钓鱼探测与城市传送点各是独立用途。", [
        ("攒到一笔晶片代币，你会马上让梅亚解析方块吗？", "GARTEN PLAY",
         [("现在解析，看看会出什么", "i"), ("先留着，慢慢凑够下一批", "y")]),
        ("旧市街能用晶片探测找庭园入口。你是现找还是改天？", "GARTEN PLAY",
         [("沿街探一圈，把入口先找出来", "p"), ("照眼下的委托走，之后顺路再找", "q")]),
        ("走在梅瑟达姆海岸，晶片探测能帮你找钓点。你怎么走？", "PLAY NOTE",
         [("顺路探一遍，找到合适的位置就钓", "p"), ("照自己的步子逛，遇到了再停", "w")]),
    ]),
    ("港都买哪样", "港都格雷妮、白鲸亭和码头据第一部实玩。", [
        ("格雷妮商店有礼物和《泰雷尔通讯》。你先把钱花在哪边？", "PLAY NOTE",
         [("挑一件适合某位伙伴的礼物", "r"), ("买新一期通讯，看看港都这段故事", "s")]),
        ("在白鲸亭买到食谱，你回到料理菜单先做什么？", "PLAY NOTE",
         [("做份新菜，看看美食家点数怎么变", "g"), ("先把食谱收着，继续在梅瑟达姆逛", "w")]),
        ("到格雷妮商店旁的码头，牧野在那儿。你先做什么？", "PLAY",
         [("过去跟牧野聊，问问这一带的事", "o"), ("先去试港里的钓点", "t")]),
    ]),
    ("电影与同伴", "电影选伙伴、买小册子及短前替换。", [
        ("艾克斯特尔戏院能约两人看电影。你怎么挑同伴？", "PLAY NOTE",
         [("选这部电影我最想一起看的人", "r"), ("选连结记录还不多的人", "g")]),
        ("看完《律师章的守护者》能买小册子。你现在买吗？", "PLAY NOTE",
         [("当场收下，以后嫌难找", "c"), ("先留着米拉，继续港都日程", "y")]),
        ("逛到昆西冰果室，柜台有泡芙食谱和布丁。你想先买什么？", "PLAY NOTE",
         [("买食谱，下次也能自己做", "g"), ("买一份布丁，今天就吃", "h")]),
    ]),
    ("小活动怎么选", "四人牌局和游戏回收气球均有官方凭证，河畔是普通早期替换。", [
        ("玩七耀之心到最后几轮，你想侧重哪一样？", "GAMES PLAY",
         [("留住现有手牌，看最终怎么排", "y"), ("优先试能改变场面的一张牌", "i")]),
        ("在特里昂购物中心用 FIO 找气球，倒计时开始。你怎么飞？", "GAMES PLAY",
         [("先绕近处，不漏眼前能拿的", "q"), ("先看看远处有哪些，再顺着路线回来", "w")]),
        ("河畔钓着钓着已经有一条新鱼。你会继续等另一种吗？", "PLAY NOTE",
         [("多钓一会，看看这片水还能出什么", "c"), ("先收竿，往下一个剧情点走", "q")]),
    ]),
    ("把空闲分给什么", "礼物、电影与连结事件不共享触发条件。", [
        ("有单人和双人连结事件可挑，你会先看哪一种？", "LINK PLAY",
         [("先补一位同伴还没讲完的过去", "r"), ("看两位平时不常单独相处的人", "o")]),
        ("在首都拿到可送的礼物。你会怎么处理？", "PLAY NOTE",
         [("现在找对应的人，听听对方反应", "r"), ("先收着，下次碰面再送", "y")]),
        ("和同伴看过电影，还没跟上当晚主线。你想先干什么？", "PLAY NOTE",
         [("去街上逛一段，看看夜里有什么变化", "w"), ("直接去会合，早点知道下一章怎么接", "q")]),
    ]),
    ("够用以后要不要多玩", "庭园记录、港都委托、钓具商店是不同取舍。", [
        ("童话庭园这层已经过了，重复探索还有奖励。你怎么选？", "GARTEN PLAY",
         [("再走一轮，补上刚才缺的记录", "c"), ("先走主线，有新的层再回来", "q")]),
        ("在梅瑟达姆看到布告栏上找东西的委托。去海岸前接吗？", "PLAY",
         [("先接下，在港里问问该去哪边找", "q"), ("先去海岸看看，回来再办", "w")]),
        ("巨蟹座钓具店有手套和鱼饵。这趟只买一样，你挑哪个？", "PLAY NOTE",
         [("买没收的钓具，以后也能带着用", "g"), ("先补鱼饵，打算马上钓一轮", "t")]),
    ]),
    ("两批人各忙各的", "以第一部的视角变化和前期伊帝斯回顾。", [
        ("第一部从港都转回代理万事屋时，你更在意什么？", "SELECT PLAY",
         [("同一阵子，两边怎么把线索接上", "p"), ("换了主角以后，万事屋变成什么样", "r")]),
        ("梅瑟达姆的白鲸亭和码头，你更想再看看哪个？", "STORY PLAY",
         [("白鲸亭里能歇脚，还有人可聊", "h"), ("沿着码头走，对这座港都更有印象", "w")]),
        ("回头想伊帝斯的旧市街，你更在意它的哪一面？", "STORY PLAY",
         [("大家有各自的店和日子", "h"), ("万事屋有事没事都能再回去", "r")]),
    ]),
    ("庭园玩到手的东西", "回顾第一层即可，其他替换独立。", [
        ("走完童话庭园的第一层，你最想继续做哪件事？", "GARTEN PLAY",
         [("换一批人，再试几片区域", "i"), ("把各处见过的东西补进笔记", "c")]),
        ("第一次让梅亚解析方块，你比较喜欢这一幕的什么？", "GARTEN PLAY",
         [("这个世界的终端和菜单会怎么表现", "a"), ("终于能把攒来的代币换成东西", "y")]),
        ("第一次找到了庭园入口，你还愿意在街上多留意什么？", "GARTEN PLAY",
         [("其他地图有没有没发现的入口", "w"), ("路上能收起并留着的晶片", "c")]),
    ]),
    ("看过的电影、见过的人", "早期电影与连结事件可分别答。", [
        ("在黎Ⅱ和同伴看完电影后，你最愿意留下些什么？", "PLAY NOTE",
         [("影院小册子，回头能查这部片", "c"), ("约这两位同伴一起看片的片段", "r")]),
        ("看到一段双人连结事件，你之后更记得哪一点？", "LINK",
         [("没想到两人平时会这样聊", "o"), ("其中一个人终于说了自己的事", "r")]),
        ("逛格雷妮商店买礼物时，你最喜欢什么？", "PLAY NOTE",
         [("看见某件东西就想起某位伙伴", "r"), ("不同城市有可以慢慢收的东西", "c")]),
    ]),
    ("还愿意回去一趟的地方", "早期海岸与后段卡牌、基础选章各一。", [
        ("重去梅瑟达姆一次，你最想补哪段？", "PLAY NOTE",
         [("以前沿海岸走得太快，少钓了几处", "c"), ("港口闲逛和夜里的对话", "o")]),
        ("玩过七耀之心后，你还想再开一桌的是哪一点？", "GAMES PLAY",
         [("换几个同行的人，看这局会怎样", "o"), ("看不同种类的牌怎么凑到一起", "p")]),
        ("如果从第一部重开，两边的顺序你会怎样安排？", "SELECT PLAY",
         [("换个顺序试试，看这回先知道什么", "i"), ("按原顺序走，先留住熟悉的叙事节奏", "s")]),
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
            'interpretation_boundary': "只用二代单人本篇的章节并行、童话庭园、伊帝斯生活与小游戏；不要求继承存档、付费 DLC 或后日谈。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.kuro-no-kiseki-2-cle", "英雄传说 黎之轨迹Ⅱ -绯红原罪-", ["steam-2113920"],
    "Steam Windows App 2113920，云豹娱乐《英雄传说 黎之轨迹Ⅱ -绯红原罪-》，正式 public Build 16257954。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 显示 2023-01-25，云豹东亚公告为 2023-01-26，日语语音，繁中与韩文界面和字幕。",
           "与前作 1811950 及 NIS America 另行发行的 Trails through Daybreak II (2668430) 区分。",
           "小游戏或后期连结问题在题位内保留序幕、第一部和庭园入口的替代。",),
)]
