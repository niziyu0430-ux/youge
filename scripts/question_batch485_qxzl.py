"""三国志-群雄涿鹿 Steam Windows 单人本体专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'QUNXIONGZL_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "神之右手 Steam Windows 本体与简中指令",
           "https://store.steampowered.com/app/2590940/_/",
           "精确名称与发行日期、Windows 64 位、单人，AI势力随时间运作，太守自动管理所在城。可选择势力、看城市颜色、发展农业商业人口、运送物资、开仓、赏赐、安排太守、查看武将、限定月份选拔、赐婚等游戏选项。",
           "精确区分官方名，题设依历史正式 PC 本体已玩内容，不对当前连接作保证。"),
    source("VIDEO", "欧小糕发布后的PC游戏同名实况",
           "https://www.bilibili.com/video/BV1EM411Q7iE/",
           "2023-11-04 首发实况用原名三国志-群雄涿鹿，可用于识别当时已可玩的同一作品。",
           "精确指令与选项用官方产品介绍和实机图验证。", "firsthand"),
    source("CITY", "官方实机：平原城台账与底栏",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2590940/ss_cd4351ab8e8c3673178a1c6f2426c3a6ec849c3c.1920x1080.jpg?t=1698125916",
           "刘备开局界面，城池信息列太守、金钱、粮、土地、商业、人口和民忠，顶菜单保存游戏进度、游戏指南、全部武将。",
           "神之右手用于 Steam 2590940 的 Windows 官方实机截图。"),
    source("PICK", "官方实机：选择势力",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2590940/ss_5a3435e7ce8df1c8cebc7cd416f367c6e4371be0.1920x1080.jpg?t=1698125916",
           "可见曹操、刘备、袁绍、董卓、马腾、刘表、孙策、袁术、刘璋及自创。",
           "神之右手用于 Steam 2590940 的 Windows 官方实机截图。"),
    source("MAP", "官方实机：城池颜色和河流",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2590940/ss_04be770fe286e2e01f91a8926ed804d238b4b0da.1920x1080.jpg?t=1698125916",
           "地形地图有城池、树林、河流，旗子颜色区分城池归属。",
           "神之右手用于 Steam 2590940 的 Windows 官方实机截图。"),
    source("SELECT", "官方实机：确认参与武将名单",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2590940/ss_46c70d821d601e71b3fd8a1c9cb5e7dd23e9dc55.1920x1080.jpg?t=1698125916",
           "列姓名、势力、城市、魅力、智力、体力、忠诚等字段，可滚动查阅。",
           "神之右手用于 Steam 2590940 的 Windows 官方实机截图。"),
    source("RESULT", "官方实机：确认比赛结果",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2590940/ss_d0b86cc81045a53788542810dd21a3cce2a4b912.1920x1080.jpg?t=1698125916",
           "武将选拔结算有数值表和人物旁白，通知新武将将加入。",
           "神之右手用于 Steam 2590940 的 Windows 官方实机截图。"),
    source("WED", "官方实机：赐婚后弹窗",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2590940/ss_d924f0521cbebdece6151ae5baceea2f1ef3cbb1.1920x1080.jpg?t=1698125916",
           "红色事件框、婚礼插画和对白，在名单中可激活婚礼事件。",
           "神之右手用于 Steam 2590940 的 Windows 官方实机截图。"),
    source("UI", "官方实机：平原的地图与游戏菜单",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2590940/ss_52876db48c594a4c72b8d2f8a143438b04ff52b6.1920x1080.jpg?t=1698125916",
           "在俯视图上打开平原城，底栏为内政，顶栏为存档、指南与全部武将；地图另一版只作画面证据。",
           "神之右手用于 Steam 2590940 的 Windows 官方实机截图。"),
]


GROUPS = [
    ("初次选势力", "区分进入熟悉角色、探索菜单和先看地图。", [
        ("开局认人", "选择势力一排人像，你会先点谁？",
         [("点刘备，把熟悉的人从头玩起", "r"), ("点自创，开个自己的势力", "i")], "PICK STORE"),
        ("袁绍和孙策", "再开一局，在袁绍和孙策之间，你想试哪边？",
         [("选袁绍看他在这张图上的开局", "w"), ("选孙策，想围着这个人玩一局", "r")], "PICK MAP"),
        ("落在平原", "刘备进到平原，开局画面先看哪一块？",
         [("先认地图上自己的旗色", "navigation_information_review"), ("点平原，看它有什么数值", "management_status_review")], "CITY MAP STORE"),
    ]),
    ("平原的第一笔", "比较农业、商事、人口和暂缓的实际按钮。", [
        ("发展第一项", "点开平原，农业和商业都能做，你先选什么？",
         [("点发展农业，先看看土地值变化", "g"), ("点发展商业，先看看商业值变化", "y")], "CITY STORE"),
        ("城里人员", "城池资料里看见人口，有空办一件内政你会？",
         [("先点发展人口，接着看看人数", "g"), ("先做发展商业，人口随后再管", "y")], "STORE CITY"),
        ("钱粮旁边", "刚开城内政，粮食和民忠都在眼前，你先怎么做？",
         [("去看开仓济民的选项", "h"), ("留着这份粮，先发展农业", "y")], "CITY STORE"),
    ]),
    ("正在变的地图", "比较读旗帜、回到城和查可用面板。", [
        ("颜色线索", "地图换了颜色旗子，你会先做什么？",
         [("先按颜色找它属于谁", "navigation_information_review"), ("回君主城看刚才的经营进度", "y")], "MAP STORE"),
        ("看河两边", "一条河隔开好几座城，你先把注意放哪？",
         [("顺着河看两岸的城名", "w"), ("点最近一座可管理的自家城", "management_status_review")], "MAP CITY STORE"),
        ("还没弄清图", "过了几天，仍不清楚哪块是自己能管的，你会？",
         [("开游戏指南，先读城池的说明", "navigation_information_review"), ("在地图上认自己的旗，再点进去", "p")], "CITY MAP STORE"),
    ]),
    ("一城还是多城", "区分分工、完成单城和查看资源安排。", [
        ("第一回任命", "手下有第二座城时，你先给它做什么？",
         [("打开任命，定一个太守", "y"), ("先看君主所在那座城还缺什么", "g")], "STORE CITY"),
        ("太守自动", "别处太守在自动办事，你现在想看哪里？",
         [("回君主城，把尚未做完的内政接上", "y"), ("翻地图看看另一座城的太守和变化", "management_status_review")], "STORE CITY MAP"),
        ("城里粮账", "己方另一城也能收物资，这会儿你怎么做？",
         [("打开运送物资，看看能送多少粮", "y"), ("先把这份粮留在君主城", "management_status_review")], "CITY STORE"),
    ]),
    ("人物表先看哪边", "比较故事角色、数值筛选和自行尝试安排。", [
        ("顶栏全部武将", "想找一位认得的三国人物，你会先用哪个入口？",
         [("打开全部武将，直接找名字", "r"), ("先回到他的势力城，看看归属", "navigation_information_review")], "CITY MAP STORE"),
        ("选拔名单", "武将选拔翻到人选表，你第一眼看哪列？",
         [("先找有没有自己想用的名字", "r"), ("在智力和魅力两栏看看差别", "management_status_review")], "SELECT STORE"),
        ("选拔之后", "选拔结束，旁白报了新人，你先想干什么？",
         [("先翻结果表，看看他是什么样的人", "r"), ("回去看看下个月要办的城务", "q")], "RESULT CITY STORE"),
    ]),
    ("城务和人情", "区分人物关系、游戏内经济与进度取舍。", [
        ("赏赐还是发展", "手里存下一点金钱，这次在平原先点什么？",
         [("给熟悉的武将点赏赐", "r"), ("留钱给下一轮的城市发展", "y")], "CITY STORE"),
        ("开仓后", "在城内办完开仓，你下一个动作是？",
         [("留在城里看民忠变了多少", "management_status_review"), ("去武将名单，看看这阵子谁到了城里", "r")], "CITY STORE"),
        ("婚礼功能", "看到城池底栏的赐婚，这盘你怎么安排？",
         [("打开看看本城有哪些人物可选", "r"), ("留到后面，先管土地和商业", "y")], "WED CITY STORE"),
    ]),
    ("游戏走过一个月", "比较即时模拟的节奏、自主行动和保留进度。", [
        ("游戏日期变了", "抬眼看到顶栏日期变化，你先翻哪里？",
         [("扫一遍自己势力几城有没有变化", "management_status_review"), ("接着点君主城，把内政安排完", "y")], "CITY MAP STORE"),
        ("武将选拔月", "到了能办武将选拔的月份，你先点哪个？",
         [("打开武将选拔，看本届都有谁", "r"), ("先把君主城的农业或商业办完", "y")], "STORE CITY SELECT"),
        ("今天就玩到这", "在平原忙了一阵要下线了，你准备怎么收尾？",
         [("直接按顶栏保存，现在停", "game_recording"), ("先把眼前那项城务做完，再保存", "q")], "CITY UI"),
    ]),
    ("地图怎么回看", "比较图形识别、说明信息和数值变化。", [
        ("先读平原", "平原城门和台账一起弹出来，你停在哪一半？",
         [("城门小人的衣服和旗子", "a"), ("下方城池的土地和人口两栏", "management_status_review")], "CITY UI"),
        ("下一步还没定", "城的底栏那么多按钮，这次先开哪个帮助判断？",
         [("查游戏指南，先认图标", "navigation_information_review"), ("开全部武将，看这局角色都到了哪", "r")], "CITY UI"),
        ("新局前保存", "保存过刘备这盘后，还能再玩一会儿，你想？",
         [("继续留在平原，等现在这几项发展", "g"), ("开新局换自创，看看起点不同在哪", "i")], "CITY PICK STORE"),
    ]),
    ("地形和色块留下", "比较画面和功能辨识的印象。", [
        ("几座城哪边清楚", "回想初见势力图，最记得什么？",
         [("河两边散着小城和林子", "a"), ("认出同一个颜色就是一家的过程", "navigation_information_review")], "MAP STORE"),
        ("城门那层", "闭眼想起平原画面，哪一处最容易浮起来？",
         [("黄屋顶下面站着一排小人", "a"), ("城门下面金钱粮食的表", "management_status_review")], "CITY UI"),
        ("自创人像", "回想选势力那一屏，什么最容易让你认出它？",
         [("老人物的衣服和相貌颜色", "a"), ("自创位置是黑色轮廓", "i")], "PICK"),
    ]),
    ("城怎么发展", "比较数字进度、人物来去和自有节奏。", [
        ("手上的城", "回想刚开始经营平原，哪件事让你觉得是自己做出来的？",
         [("土地和人口终于慢慢变多", "g"), ("看懂一张图里几个城各自归谁", "navigation_information_review")], "CITY MAP STORE"),
        ("交出去的事", "有城交给太守后，哪点让你记得最深？",
         [("自己能集中把君主城做细一点", "y"), ("有一段时间可以只看图怎么变", "pace_flexible")], "STORE CITY"),
        ("钱粮变化", "回看几次城池发展，你最有感觉的是什么？",
         [("看数字长起来，知道这一趟没白忙", "g"), ("时间一直在走，周围势力也在变", "w")], "STORE CITY MAP"),
    ]),
    ("人物自己生长", "比较形象、关系和选择取舍。", [
        ("新人出现", "选拔带回一位新武将，你记得哪件事？",
         [("旁白报出的名字", "r"), ("结果表里新人的几项数值", "management_status_review")], "RESULT SELECT STORE"),
        ("红框婚礼", "想起那次游戏婚礼，留下的是哪点？",
         [("红绿衣服和一群围过来的人", "a"), ("两个名单里的角色后来成了一家", "r")], "WED STORE"),
        ("最初点的人", "回想开局选刘备或另一位，你最想记住什么？",
         [("是谁被我选中，后来走到哪一步", "r"), ("颜色和城池在地图上怎样展开", "w")], "PICK MAP STORE"),
    ]),
    ("下回到哪一页", "观察再开一局或接续经营的实际欲望。", [
        ("下次打开平原", "退出刘备这一盘后，还会惦记什么？",
         [("平原下一次该先办哪项城务", "y"), ("几个人物这盘还能不能留下来", "r")], "CITY STORE"),
        ("重开选另一个", "重开时看见好几方势力，你最想试什么？",
         [("换个熟悉的三国人物，看故事怎么变", "r"), ("选一个没做过的初始位置，看图会怎样", "w")], "PICK MAP STORE"),
        ("接着存档玩", "回到保存过的那盘，你更期待接着看什么？",
         [("几座城接下来会发展成什么样", "g"), ("这盘还能遇到哪些角色事件", "r")], "CITY RESULT WED STORE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'QUNXIONGZLS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'QUNXIONGZL_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里只记录你在这款三国模拟器里怎样看地图、经营城池和留意人物。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="sanguozhiqunxiongzhuolusteam", title="三国志-群雄涿鹿", game_ids=["steam-2590940"],
    scope="神之右手 2023年10月23日发行的 Steam Windows 单人本体。以简中版城池界面、即时模拟、势力选择和人物事件为范围。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 商品名确切写三国志-群雄涿鹿，涿字保留。群雄逐鹿只能作该 SKU 的常见误写别名。与其他同类三国游戏无关。",
        "Steam 标注单人以及 Windows，系统要求列有宽带；题目不依赖实时区服或联网状态。",
        "只用城池面板、关系与像素图，物资均为游戏账目。无东汉马场押注、军事指令做法或历史实战建议。",
    ],
    modes=[dict(id='default', label="三国志-群雄涿鹿 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
