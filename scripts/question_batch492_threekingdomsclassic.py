"""SEEAT 三国志经典 Windows 和 macOS 专属题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("TKC_store", "SEEAT 三国志经典 Steam",
           "https://store.steampowered.com/app/4818580/?l=schinese",
           "official_store", "九个历史剧本、动态立绘、历史事件与寿命开关、观战、工坊、Scenario Studio。"),
    source("TKC_guide", "SEEAT 官方网站和手册入口",
           "https://threekingdoms-classic.web.app/",
           "official_store", "城市经济农业治安、武将人物关系和列传、观战、外交与附加内容。"),
    source("TKC_patch", "SEEAT 官方更新数据",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=4818580&count=40&maxlength=3000",
           "official_update", "1.8.6（1850460852988225）开局势力武将预览和剧本新增选项；1.8.4 地图显示；1.8.1 官方附加内容。"),
    source("TKC_jiangxia", "官方江夏政务与研究窗",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4818580/d99a78da6eb4b0da1d219fb1c315177701951611/ss_d99a78da6eb4b0da1d219fb1c315177701951611.1920x1080.jpg?t=1790868943",
           "official_store", "江夏经济农业、两类研究、选择武将、继续或全部研究、预计下月金和近期事件。"),
    source("TKC_zhuge", "官方诸葛亮孔明详情",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4818580/e18fa4a183d90d34e2c58b5b490e72a092c1c383/ss_e18fa4a183d90d34e2c58b5b490e72a092c1c383.1920x1080.jpg?t=1790868943",
           "official_store", "诸葛亮孔明的立绘、特技、人物介绍、人物关系与列传区。"),
    source("TKC_new", "官方创建新武将",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4818580/0ea0680d93c10b69915dc20a2159fff526351d92/ss_0ea0680d93c10b69915dc20a2159fff526351d92.1920x1080.jpg?t=1790868943",
           "official_store", "姓、名、字、自动/手动生年、随机生成、列传和保存。"),
    source("TKC_watch", "官方演变回放界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4818580/5d8ba56a6e3b9e611c946c3c7c276b54fba1a093/ss_5d8ba56a6e3b9e611c946c3c7c276b54fba1a093.1920x1080.jpg?t=1790868943",
           "official_store", "三色版图、阶段记录、播放键和进度条。"),
    source("TKC_event", "官方历史事件画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4818580/9fd1db270597eb864c40bf34a74d1a29525f439a/ss_9fd1db270597eb864c40bf34a74d1a29525f439a.1920x1080.jpg?t=1790868943",
           "official_store", "大图、单框事件说明和确认。"),
    source("TKC_map", "官方开局策略地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4818580/b4d1805413df189c87fe8c8d037cc17d363d3e03/ss_b4d1805413df189c87fe8c8d037cc17d363d3e03.1920x1080.jpg?t=1790868943",
           "official_store", "地形图、势力颜色、左侧城市信息与右侧命令栏。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("city", "江夏内政", (
        ("打开江夏，眼下只能核对一项，你先看什么？",
         "看城里的经济和农业|看驻留武将目前都有谁", "y c", "TKC_jiangxia"),
        ("江夏下月账还在右边，你这回先做哪件事？",
         "展开月度金收支|翻隔壁的近期事件", "y s", "TKC_jiangxia"),
        ("江夏要留人做政务，你先按什么挑？",
         "照角色擅长的事务来|先看看谁在当前城里", "b y", "TKC_guide TKC_jiangxia"),
    )),
    ("research", "政务研究分配", (
        ("研究页提示金不够全开，你怎么办？",
         "只指派当前最想做的一项|关掉研究窗，先整理城市收支", "b y", "TKC_jiangxia"),
        ("从江夏研究页切到政务，你先查哪处？",
         "翻项目列表看接下来要做什么|先看当前武将能不能派得开", "q y", "TKC_jiangxia TKC_guide"),
        ("已经开了一项研究，今天余下时间怎么用？",
         "看清原研究的进度再决定|关窗去读近来的事件", "f s", "TKC_jiangxia"),
    )),
    ("faction", "开局和势力武将", (
        ("在新开局的势力选择页，你要不要先点势力武将？",
         "先看都有哪些人在这一势力|先按初始版图喜欢哪个来选", "c w", "TKC_patch TKC_map"),
        ("选到 194 年徐州混战和 209 年赤壁之后，你更想开哪个？",
         "开 194 年，看徐州开局的一组人|开 209 年，看赤壁后的版图", "r w", "TKC_guide"),
        ("开局可设置武将寿命和历史事件，你会先核对什么？",
         "按史实寿命安排熟人物|先确认历史事件会不会触发", "r s", "TKC_store"),
    )),
    ("bios", "诸葛亮孔明的人物页", (
        ("点开诸葛亮孔明，左边立绘右边资料，你先翻什么？",
         "看人物关系那一栏|去读他的列传", "c s", "TKC_zhuge"),
        ("孔明的列传看完，你更想接着看哪块？",
         "看介绍里没对上的人物关系|回江夏看他在城里干什么", "c y", "TKC_zhuge TKC_jiangxia"),
        ("给诸葛亮安排城内事务前，你第一步想做什么？",
         "核对详情写的特技|回城页看看已经在任的几个人", "b y", "TKC_zhuge TKC_jiangxia"),
    )),
    ("newhero", "自创武将", (
        ("创建新武将时，生年你会手填还是交给游戏？",
         "手填，想让人物活在指定的时期|用自动，先把人放进剧本试试", "s i", "TKC_new"),
        ("新武将已经填完姓名，临保存前你会先做啥？",
         "写几句自己的列传|先把头像和资料弄顺眼", "s a", "TKC_new"),
        ("从创建页底下看到「随机生成」，你会怎么开头？",
         "随机一个再按想法慢慢修|从名字到经历从头定", "i r", "TKC_new"),
    )),
    ("studio", "短目标和写对白", (
        ("在 Scenario Studio 做新剧本，先定什么？",
         "先填短期目标和结局|先写第一段事件对白", "q s", "TKC_store TKC_patch"),
        ("地图上能改城市资源，也能动人物分布，你先改哪块？",
         "调几座城市已有资源|把主角放到一个没待过的城市", "y i", "TKC_store"),
        ("自己做完剧本还有时间，你去干什么？",
         "进游戏把剧本开头实际跑一遍|导出 ZIP 方便留一份", "t y", "TKC_store TKC_patch"),
    )),
    ("viewer", "旁观与回放", (
        ("今晚不想逐回合点，你会从哪个入口继续？",
         "开观战，看局势自己变化|打开已经打过的战役回放", "w s", "TKC_store TKC_guide TKC_watch"),
        ("回放里地图颜色一直换，你怎么重看一段？",
         "拖进度条找发生变化的地方|顺左边记录找想重看的事件", "f s", "TKC_watch"),
        ("看到史书里出现一段想留的故事，你要先做什么？",
         "先找对应年份再回放|接着读同一时期的其他记录", "p s", "TKC_store TKC_watch"),
    )),
    ("content", "工坊附加内容", (
        ("附加内容可看官方剧本和立绘包，你先挑哪类？",
         "试一个不同目标的剧本|找官方旧画风的立绘包", "w a", "TKC_store TKC_patch"),
        ("想用工坊内容改一处，你更愿意先试哪项？",
         "换回旧风格的人物图|加一组新武将到剧本", "a c", "TKC_store TKC_patch"),
        ("新剧本装好了，今晚只想熟悉开局。你从哪看起？",
         "先看它给的短期目标|先去开局面板把不同力量都看一遍", "q w", "TKC_store TKC_patch"),
    )),
    ("change", "历史事件回顾", (
        ("三国志经典的历史事件，哪种画面你记得更清？",
         "事件弹窗的大幅人物故事图|看完故事后回到版图的那次变化", "a w", "TKC_event TKC_map"),
        ("想起九个年代，最想重温哪一段？",
         "189 年反董卓联盟的开端|234 年星落五丈原的晚期", "s r", "TKC_guide"),
        ("地名跟年代一起变时，哪个瞬间让你记得住？",
         "鱼复改名永安|秣陵换成建业", "w s", "TKC_store"),
    )),
    ("townmemory", "城务节奏回顾", (
        ("在江夏待了几个月，你最常回头看哪个栏？",
         "经济农业和当月收入|当前负责事务的人", "y c", "TKC_jiangxia"),
        ("想到推进下一阶段前的习惯，你会先确认啥？",
         "月度金够不够下次用|右边近期事件有没有遗漏", "y s", "TKC_jiangxia"),
        ("你最有印象的是哪种城务进度？",
         "研究终于能指派适合的人|一轮轮把城市经济和农业做起来", "b g", "TKC_guide TKC_jiangxia"),
    )),
    ("creation", "自建人物风格回顾", (
        ("想起你自创的武将，你最记得哪项自己填的？",
         "他的名字和短列传|头像和人物搭配", "s a", "TKC_new TKC_store"),
        ("你上次最愿意花在哪项编辑上？",
         "把新武将生平写顺|把一个新剧本的开场设好", "s i", "TKC_new TKC_store"),
        ("在别人分享的工坊剧本里，你最爱留意什么？",
         "新的对白怎么写|地图上的势力和人物怎么换了", "s w", "TKC_store"),
    )),
    ("rhythm", "观战与亲自任用回顾", (
        ("再玩一晚三国志经典，你更想做什么？",
         "去布置自己城内的事务|开一场观战看看电脑的故事", "y w", "TKC_guide"),
        ("回放看过几次，你常留意的是哪边？",
         "阶段文字记录|地图各块颜色演变", "s w", "TKC_watch"),
        ("第一次意识到孔明不只是一张属性页，你是因为什么？",
         "看到了他与别人的关系|发现同一人物能管不一样的事务", "s b", "TKC_zhuge TKC_guide"),
    )),
]


PACKS = [pack(
    "threekingdomsclassic", "三国志经典", ["steam-4818580"],
    "Steam Windows、macOS 4818580，SEEAT 正式 1.8.6",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("以 SEEAT 官方手册、当版剧本、武将页、江夏政务、观战和 Scenario Studio 为据，区分光荣三国志和其他同名作品。",),
)]
PACKS[0]['sources'] = SOURCES
