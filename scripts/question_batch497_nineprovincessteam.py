"""問鼎九州工作室 2025 PC 攻城三国志战略版问卷。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("GCS_steam", "問鼎九州工作室 4181050 Steam 中文本体",
           "https://store.steampowered.com/app/4181050/?l=schinese",
           "official_store", "历史城市、大地图、离线收益、名将与觉醒、可改写剧本。"),
    source("GCS_tap", "同工作室《攻城三国志-战略版》PC 游戏概览",
           "https://www.taptap.cn/app/791936/all-info?platform=steam",
           "official_store", "洛阳、长安、寒霜雪山、荒野、同服地图、太守称号、名将与离线产出。"),
    source("GCS_server", "同 Steam App 玩家的区服亲历",
           "https://steamcommunity.com/profiles/76561198114064067/recommended/4181050/",
           "firsthand_gameplay", "玩家报告该 App 有多区服，按区服识别旧进度。只用于熟区服和新开局的取舍。"),
    source("GCS_players", "同 Steam App 玩家的城池与名册经历",
           "https://steamcommunity.com/id/xxadonisxx/recommended/4181050/",
           "firsthand_gameplay", "Steam 4181050 体验描述，确认多人、城市成长、收集武将和不同玩法节奏。"),
    source("GCS_moon", "问鼎九州官方月满九州主图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4181050/46aa18e5045043a1da65476d7a021eb7fc6c38f6/ss_46aa18e5045043a1da65476d7a021eb7fc6c38f6.1920x1080.jpg?t=1790045135",
           "official_store", "月面轮廓内的地图、远山、共赴山河标题；为官方展示画面。"),
    source("GCS_sand", "问鼎九州官方圆形沙盘画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4181050/606585b57b7219eb60b0aaf528791d5366b2dd66/ss_606585b57b7219eb60b0aaf528791d5366b2dd66.1920x1080.jpg?t=1790045135",
           "official_store", "圆形木制沙盘，月色火把，俯视城镇模型；为官方展示画面。"),
    source("GCS_factions", "问鼎九州官方魏蜀吴旗帜画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4181050/6ea6e739993f1e2794d651c3377190e1be908186/ss_6ea6e739993f1e2794d651c3377190e1be908186.1920x1080.jpg?t=1790045135",
           "official_store", "月下沙盘里的三色旗与掌印人物；仅用于对应阵营美术。"),
    source("GCS_pair", "问鼎九州官方双人沙盘画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4181050/5c96e9d31d3285e4931ba8dc625bf3024d944292/ss_5c96e9d31d3285e4931ba8dc625bf3024d944292.1920x1080.jpg?t=1790045135",
           "official_store", "月色圆沙盘和两位人物对视；为官方展示画面。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("server", "续玩时选择区服", (
        ("入口列了不少区服，你今晚要续旧进度还是试新区？",
         "回一直玩的区继续理城池|选一个以前没进过的区开局", "h w", "GCS_server GCS_steam"),
        ("有人约在另一个区玩，你手头旧城已经经营了一阵。怎么办？",
         "去朋友约的区一起开头|先回旧区做完原定的事", "o y", "GCS_server GCS_steam"),
        ("一时没认出原先的区服，你先怎么做？",
         "按记下的区名找旧进度|去自己想试的新区玩一小段", "y i", "GCS_server GCS_players"),
    )),
    ("city", "洛阳长安两城偏好", (
        ("逛到有洛阳和长安的大图，你想先落在哪一处？",
         "先看熟悉的洛阳城内事项|沿地图去看看长安和周围", "h w", "GCS_tap GCS_steam"),
        ("刚回城池只能做一项，你愿意把时间留给哪边？",
         "先把当前这座城的经营理顺|再去看还不熟的历史名城", "y w", "GCS_tap GCS_players"),
        ("在洛阳、长安之间来回几次后，你这次会先看哪一层？",
         "手里已经有进度的城务|两座城在共用图上的位置", "y p", "GCS_tap GCS_steam"),
    )),
    ("prestige", "太守与协作取舍", (
        ("同一张地图有城市太守称号，你打算留意称号还是城务？",
         "看看自己常去的城现在谁任太守|照原计划把自己的城务处理完", "o y", "GCS_tap"),
        ("太守身份和积累城内产出，你今天更想接上哪个目标？",
         "留点时间看看太守目标的进度|优先核对离线带回的资源", "k g", "GCS_tap GCS_steam"),
        ("进入同服地图，你会先看自己熟悉的区域还是玩家动态？",
         "看这轮有哪些城换了太守|回自己那片区域核对收获", "o y", "GCS_tap GCS_steam"),
    )),
    ("away", "离线产出与回访", (
        ("一上线就有离线产出，收下后你把时间先留给哪？",
         "给常用人物补一项养成|回地图认原来没看过的城", "g w", "GCS_tap GCS_steam"),
        ("今天只有十分钟，城务和列传都想看，怎么分？",
         "收好离线收益再整理一座城|把几分钟集中留给一段人物列传", "y s", "GCS_steam GCS_tap"),
        ("临下线时你忍不住多看一眼哪个部分？",
         "把当前城里可处理的事做完|打开武将名册认一下新人物", "q c", "GCS_tap GCS_players"),
    )),
    ("hero", "同名册人物选择", (
        ("名册里可以看诸葛亮、周瑜和貂蝉，你先看谁？",
         "翻诸葛亮或周瑜的故事|看貂蝉的角色资料和画法", "s a", "GCS_tap GCS_steam"),
        ("开了几张人物后，你是接着收人还是先养成？",
         "继续在名册找还没见过的人|拿一位常用武将慢慢开觉醒", "c g", "GCS_tap GCS_steam GCS_players"),
        ("名册里同一位人物已有不同版本，你要优先比什么？",
         "搞清 SP 诸葛亮和旧形象的差别|沿周瑜的几个形象各看一遍", "p a", "GCS_tap GCS_steam"),
    )),
    ("scenario", "历史假设的开局", (
        ("有些剧本能改写历史，你想先开哪一类？",
         "沿官渡的熟故事体验一轮|试一个麦城有不同结局的剧本", "s i", "GCS_tap GCS_steam"),
        ("想换剧本但今晚只玩一段，你会先留意什么？",
         "看目前这一段历史想讲谁|找还没触发过的假设结局", "r w", "GCS_steam"),
        ("熟故事刚走完，你会开新剧本还是继续做内政？",
         "再看一种可改写的结尾|回去把这局的城市经营好", "i y", "GCS_steam GCS_tap"),
    )),
    ("scenery", "九州地图阅读", (
        ("点到寒霜雪山和无尽荒野之间，你接下来想先去哪？",
         "到雪山看地貌和城的位置|到荒野找以前没到过的区域", "a w", "GCS_tap"),
        ("回到同服大地图，你是先找城名还是想认地貌？",
         "找长安、洛阳等熟地名|把荒野和雪山作方位记号", "p w", "GCS_tap GCS_steam"),
        ("打理完一座熟城，想在地图上换个视角，你怎么逛？",
         "先换到没看过的一块九州版图|回熟悉的长安一带仔细看", "w h", "GCS_tap GCS_steam"),
    )),
    ("growth", "人物觉醒取舍", (
        ("同一晚想养成两个人但材料有限，你先给谁？",
         "给手里已经在用的人|留给故事让我想养的新人物", "g s", "GCS_steam GCS_tap"),
        ("常用武将到了可以继续看觉醒的时候，你先做什么？",
         "对照各分支会改什么|先看名册里新收录的角色", "p c", "GCS_steam GCS_tap"),
        ("给熟人换了游戏装备后，你下一步更想看什么？",
         "看看人物自己的搭配变化|翻一位还没读完的名将列传", "b s", "GCS_steam"),
    )),
    ("visual", "九州视觉回顾", (
        ("月满九州的几张画面中，你一眼最容易认出哪张？",
         "圆月里面嵌着版图的主图|圆形木沙盘在火把中间", "a w", "GCS_moon GCS_sand"),
        ("魏蜀吴旗子都插在月下沙盘上，你更留意哪一块？",
         "先辨自己熟悉的那面旗|多看圆形沙盘的山川和城市", "r a", "GCS_factions"),
        ("哪种画更像你见过的《攻城.三国.志》？",
         "两人隔着沙盘相对|远山衬着一轮带地图的月亮", "a w", "GCS_pair GCS_moon"),
    )),
    ("history", "列传与城务回顾", (
        ("想起某次玩得比较久，哪种事让你舍得多留一会儿？",
         "看完一个名将的故事|把一座城市的经营收拾完", "s y", "GCS_steam GCS_tap"),
        ("想起洛阳和长安，你更记得什么？",
         "第一眼就认出的熟悉地名|留在本地慢慢做出的城务进度", "w g", "GCS_tap GCS_steam"),
        ("同服地图上玩过几周，你还会最常回看什么？",
         "各城现在的太守称号|离线回来积累多少资源", "o f", "GCS_tap"),
    )),
    ("alias", "同服和自己的长线", (
        ("回想上一次主动换区服，最让你想试的是什么？",
         "和认识的人选同一区服|看看不同开局的城怎么分布", "o w", "GCS_server GCS_steam"),
        ("想起很熟的一段城市经营，你通常靠什么接回进度？",
         "记住原来所在的区与城|看手里还在养的几个角色", "y r", "GCS_server GCS_tap"),
        ("几次上线时间都不长，哪种事你会一直做？",
         "先收离线所得补尚未成形的人|回熟城看看当下哪里还没理完", "g y", "GCS_tap GCS_steam"),
    )),
    ("names", "名将细节回顾", (
        ("已经收过几个三国人物，你更常回去看哪边？",
         "比较同一个角色的不同版本|翻以前没仔细看的人物列传", "p s", "GCS_tap GCS_steam"),
        ("回想最愿意培养的一位，你当时看中什么？",
         "他的故事或形象|他以现在的装备能继续成长", "r g", "GCS_tap GCS_steam"),
        ("再玩一晚这款，你最想重复哪部分？",
         "选一个我还没见过的剧本开局|带着几个熟人一起在同服消遣", "w o", "GCS_steam GCS_players"),
    )),
]


PACKS = [pack(
    "nineprovincessteam", "攻城.三国.志", ["steam-4181050"],
    "Steam 4181050 原生 Windows、macOS 版，問鼎九州工作室",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("交叉核该 App 的 Steam 资料、同工作室 TapTap Steam 条目及同 App 的玩家亲历。画面只问官方所示的审美标识，活动和其他发行版的账号数据未进入答卷。",),
)]
PACKS[0]['sources'] = SOURCES
