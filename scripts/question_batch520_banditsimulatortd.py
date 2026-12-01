"""塔防山贼模拟器 Steam 正式本体专属问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'BSTD_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Steam 简中店铺 · 正式本体",
           "https://store.steampowered.com/app/4267800/Bandit_Simulator_TD/?l=schinese",
           "角色以固定方格参与所有工作，种田、锻造、采集、炼丹、科技、招募与养成；架空地图与放置。",
           "采用 4267800 单人本体，排除试玩、测试支线、DLC 与未来规划。"),
    source("ach", "Steam 官方成就列表",
           "https://steamcommunity.com/achievements/4267800",
           "核对山寨扩张、万魂塔第 10 层、名将、职业、套装、筑基期、内丹、宝物等已出现的目标。",
           "只取可玩节点，不比较全网成就百分比。"),
    source("origin", "开发者 · 名将来路与名将录",
           "https://store.steampowered.com/news/app/4267800/view/713416661425719285?l=schinese",
           "1.0.16.1 正式更新为名将录未解锁的人物增加了获得渠道显示。",
           "只问查看收集来源，不凭开发日志推定未实装角色。"),
    source("sort", "正式更新 1.1.6.1",
           "https://steamcommunity.com/games/4267800/announcements/detail/1849458702687918",
           "装备和物品选择加入排序，装备能按多个词条筛选。",
           "默认分支已实装。"),
    source("lock", "正式更新 1.1.9.0",
           "https://steamcommunity.com/games/4267800/announcements/detail/1850460852979591",
           "军械库可锁定物件，新增灵兽存放。",
           "未据此虚构灵兽容量、系统价格或批量规则。"),
    source("color", "正式更新 1.1.8.0",
           "https://steamcommunity.com/games/4267800/announcements/detail/1849827110434900",
           "角色名单按稀有度显示姓名颜色；挂机时取消关卡开始通知。",
           "只用确定的界面提示与游戏内挂机节拍。"),
    source("gear", "官方截图 · 装备清单",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4267800/fb3e7f171be97b020467dc9e3fb6c212a4024ddc/ss_fb3e7f171be97b020467dc9e3fb6c212a4024ddc.1920x1080.jpg?t=1795861530",
           "多色格子、翻页、右侧并排装备词条卡。",
           "仅用游戏内显示的数据。"),
    source("dragon", "官方截图 · 赵云和灵兽画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4267800/63515ef8c46433d068d24a9f2129823ebd01a33e/ss_63515ef8c46433d068d24a9f2129823ebd01a33e.1920x1080.jpg?t=1795861530",
           "赵云面板、植被方格及青蓝色巨龙造型。",
           "不假定具体玩法触发和获得方式。"),
    source("map", "官方截图 · 架空地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4267800/fab06e406cf23b3c1cb118303f03a2720cd39b7d/ss_fab06e406cf23b3c1cb118303f03a2720cd39b7d.1920x1080.jpg?t=1795861530",
           "水系、山岭、城市图标和晋阳信息卡。",
           "地图为虚构，题面只问游戏界面。"),
    source("altar", "官方截图 · 山寨太极建筑",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4267800/6766b81c5b69b32ebebfd387f6a177ec8c7380c7/ss_6766b81c5b69b32ebebfd387f6a177ec8c7380c7.1920x1080.jpg?t=1795861530",
           "山寨草地、道路、立碑、太极样式建筑及周边装饰。",
           "只问游戏美术和视察，不猜功能。"),
    source("job", "官方截图 · 角色转职面板",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4267800/d0d9b03ae639c8d1a8eb29fdb40d0d697a21110a/ss_d0d9b03ae639c8d1a8eb29fdb40d0d697a21110a.1920x1080.jpg?t=1795861530",
           "转职预览、分支、小人物头像、技能图标和确认。",
           "不依据单图推广到所有职业。"),
    source("farm", "官方截图 · 山寨田地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4267800/3bc2db466755ad6f05eb675bb9859848a75eaf05/ss_3bc2db466755ad6f05eb675bb9859848a75eaf05.1920x1080.jpg?t=1795861530",
           "田格有成熟作物、待铺地格及植物，正中游戏建筑。",
           "作用遵循固定方格和经营规则。"),
    source("roster", "官方截图 · 名将录",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4267800/40954974957862ac38719e43463d1e8139833043/ss_40954974957862ac38719e43463d1e8139833043.1920x1080.jpg?t=1795861530",
           "名将录有头像卡、下一页、筛选按钮，底部出现中级招募处。",
           "只问浏览收藏和已实装的招募处入口。"),
    source("base", "官方截图 · 山寨生产区",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4267800/5c4764f9b37b4136e5066025fb594d11cefda0ee/ss_5c4764f9b37b4136e5066025fb594d11cefda0ee.1920x1080.jpg?t=1795861530",
           "一片方格内不同建筑、固定人物和金黄树林。",
           "只问游戏内看板、排序和建设。"),
]


GROUPS = [
    ("最初的生产格", "从发展寨子的第一两项工作切入。", [
        ("山寨新空位", "山寨腾出一格，你先安排什么？",
         [("留给接下来想建的设施", "y"), ("放能开始采集的人", "g")], "store base"),
        ("成熟田和新田", "有作物成熟，旁边还有空格，你忙哪边？",
         [("先把成熟的一片处理掉", "q"), ("先规划新一块田怎么排", "y")], "farm store"),
        ("一个人空下来", "寨里有人空了，你想叫他做什么？",
         [("帮忙研究一项科技", "y"), ("去补手头缺的物资", "g")], "store base"),
    ]),
    ("地图先看哪里", "在游戏的架空地图关注新地点、游戏资讯或现有任务。", [
        ("晋阳信息卡", "地图上点开晋阳，你第一眼看什么？",
         [("城边的山河和其他地点", "w"), ("这张卡列了哪些资料", "navigation_information_review")], "map"),
        ("城区和野地", "地图上看见城市图标，也看见野外，你先看？",
         [("点开没见过的野外地点", "w"), ("看看城镇面板里有什么", "navigation_information_review")], "store map"),
        ("地图还是山寨", "回来查完一眼地图，你接着做什么？",
         [("接着点开旁边没看过的地点", "w"), ("回寨里继续整理生产", "y")], "store map base"),
    ]),
    ("招募和名将录", "有实际可看的名单、未解锁来源与招募入口。", [
        ("初次招到名将", "第一个名将来了，你先干什么？",
         [("点开看他有什么特长", "management_status_review"), ("翻名将录看新亮的一栏", "c")], "store ach roster"),
        ("名将录灰头像", "名将录有张灰头像，你会点开吗？",
         [("点开看看从哪找得到", "c"), ("继续管已经在寨里的那批人", "g")], "origin roster"),
        ("两张牌都眼熟", "名将录翻到两个熟名字，你先看哪位？",
         [("先看自己更喜欢的角色", "r"), ("先找还缺的一位", "c")], "roster origin"),
    ]),
    ("装备页怎么翻", "用真实排序与词条功能，也留基础装备浏览。", [
        ("两件装备并排", "两件装备的词条并排亮出来，你先看？",
         [("逐条比，看哪件更贴合这人", "b"), ("先找没收进套装的一件", "c")], "gear ach"),
        ("用词条筛一下", "要从一页装备里找一件，你会？",
         [("按需要的词条筛一遍", "y"), ("直接翻看还没比较过的装备", "navigation_information_review")], "sort gear"),
        ("军械库锁一件", "军械库有件舍不得换下的东西，你会？",
         [("先锁住，免得整理时弄错", "y"), ("先给常用角色配好再收拾", "b")], "lock gear"),
    ]),
    ("职业界面", "对现成配置或试做新职业的偏好。", [
        ("转职确认前", "转职页两条路都能选，你先怎么想？",
         [("看寨里哪项活更缺人", "y"), ("挑没养过的路试一试", "i")], "job store"),
        ("寨里想换人", "现有分工能用，你还想换职业吗？",
         [("维持原分工，把这批人继续养起来", "g"), ("先换一位看看区别", "i")], "store job"),
        ("角色名变色的名单", "选人名单颜色各异，你先挑谁看？",
         [("先点一位平常爱看的角色", "r"), ("按面板顺序查还缺的职业", "management_status_review")], "color job"),
    ]),
    ("领地小目标", "实际建设、显示进度和外观的选择。", [
        ("扩张到二级", "山寨扩张到二级，你接着忙什么？",
         [("先把新增用地规划一下", "y"), ("先看看刚解锁了什么", "f")], "ach store"),
        ("一片金黄树林", "寨里想添点新东西，你先在哪下功夫？",
         [("看看能不能留一片金黄树林做景", "a"), ("先给生产需要留出格子", "y")], "base farm store"),
        ("太极建筑周围", "路过太极图案的建筑，你顺手做什么？",
         [("看了这片布置，想回去排整齐", "a"), ("看清周围建筑后就继续推进度", "q")], "altar base"),
    ]),
    ("养成和收藏", "用实际达到的等级或获得的新物件增加选择。", [
        ("第一件宝物", "第一件宝物到手，你先做什么？",
         [("先看谁的配置能用上", "b"), ("去看看其他宝物长什么样", "c")], "ach store"),
        ("碰到筑基期", "有人到了筑基期，你觉得接下来？",
         [("继续养这位，看他还差什么", "g"), ("转去补还没养过的职业", "c")], "ach job"),
        ("灵兽还没安排", "灵兽暂时用不上，你会？",
         [("先存起来，以后想用再找", "y"), ("先打开资料把它认一遍", "navigation_information_review")], "lock dragon"),
    ]),
    ("安排挂机和目标", "把当前本体功能变成可做的离散选择。", [
        ("上线前的盘点", "放置一阵后回来，第一件事做什么？",
         [("看各处生产攒了多少", "management_status_review"), ("先处理自己惦记的那项升级", "g")], "store color base"),
        ("十层之后", "万魂塔第十层亮了成就，你会？",
         [("接着推下一个塔层", "k"), ("回寨里看看还有什么没建", "y")], "ach store"),
        ("炼制还是查装备", "准备下线前还剩一件事，你选？",
         [("看看寨里的游戏炼制进度", "management_status_review"), ("把适合的装备给常用角色配好", "b")], "store gear"),
    ]),
    ("山寨美术回忆", "回想代入的是建筑画面还是经营细节。", [
        ("大片成熟田", "想起寨子里的田，你最记得？",
         [("成熟那一片一下子变黄", "a"), ("人站着不动也能把活做起来", "y")], "farm store"),
        ("青蓝巨龙", "见到那只青蓝巨龙时，什么最吸引你？",
         [("颜色和身形摆在绿格上很好认", "a"), ("想知道这游戏还有哪些灵兽", "c")], "dragon lock"),
        ("太极台的颜色", "寨里那座太极样子的建筑，什么记得牢？",
         [("方格里一眼能认出来", "a"), ("我会先记它旁边的建筑怎么排", "y")], "altar"),
    ]),
    ("角色系统回顾", "游戏成长、队员兴趣和搭配三种不同动机。", [
        ("赵云资料页", "点开赵云时，什么会让你停一会儿？",
         [("看他在游戏里画成什么样", "r"), ("看一眼装备和数值栏", "b")], "dragon"),
        ("套装补齐", "凑出第一套套装，你最爽的是？",
         [("图鉴里少了一格空着的东西", "c"), ("终于能给常用角色成套穿", "b")], "ach gear"),
        ("转职头像", "看到转职页的一串小头像，你最在意？",
         [("换过去角色的样子会变", "a"), ("分支是不是可以拿来管不同的活", "y")], "job store"),
    ]),
    ("长期目录回顾", "选择愿意长期看进度的实际栏目。", [
        ("名将录翻页", "你回去翻名将录，往往因为？",
         [("记挂有个人还没收进来", "c"), ("想重新看看喜欢的角色", "r")], "roster origin"),
        ("职业成就", "解锁职业的成就为什么让你高兴？",
         [("新职业多一种可试的分工", "i"), ("累计数字又往前推了", "f")], "ach job"),
        ("装备词条颜色", "后来翻装备页，你最容易被哪样吸引？",
         [("一整排不同颜色的东西", "a"), ("挑出几件能搭在一起的", "b")], "gear sort"),
    ]),
    ("再次打开的理由", "回顾到底期待经营、目标或地图。", [
        ("看寨子发展", "隔天想开游戏，你最想先确认？",
         [("上次安排的生产有没有进度", "y"), ("有没有新角色能开始养", "g")], "store base roster"),
        ("地图还有空白", "地图还有没认过的图标，你想回去因为？",
         [("想知道那儿会是什么样", "w"), ("想完成地图上记下的一个目标", "q")], "map store"),
        ("固定角色的玩法", "这游戏里人都站在格子上，你喜欢哪点？",
         [("安排完能慢慢看寨子运转", "h"), ("重新分工后能试另一套布局", "y")], "store base"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BSTDS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'BSTD_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的格子生产、山寨建设、地图美术、人物养成和收藏界面取向。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="banditsimulatortdsteam", title="塔防山贼模拟器", game_ids=["steam-4267800"],
    scope="游戏养家工作室的《塔防山贼模拟器》Steam Windows 单人正式版及默认分支本体更新。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "原生 PC 正式本体，独立试玩和主角 DLC 不入题。",
        "军械库、灵兽存放等用官方默认分支已实装功能，同槽也有基础界面供换题。",
    ],
    modes=[dict(id='default', label="塔防山贼模拟器 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
