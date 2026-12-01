from question_authoring import SIGNALS, pack


PREFIX = "GOURMET488"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "官方简中 Steam 商店", "https://store.steampowered.com/app/3905010/_/?l=schinese", "official_store", "发行、Windows、芭拉蒂2号店、山智、食材灵感、套餐、主题家具、顾客口味", "不据宣传立不存在的具体数值"),
    reference("VERSION", "发行方 1.1.3 正式更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1849192144186509", "official_documentation", "Windows 1.1.3、显示与稳定性调整", "不将修复当成新玩法"),
    reference("BASIC", "Hannunpyo 开店与菜单实记", "https://hannunpyo.com/zh-tw/onepiece/basics/", "firsthand_gameplay", "初期经营、店内分工、船上设置、客人记录与纪念像", "不照搬繁中词形"),
    reference("FOOD", "Hannunpyo 游戏料理与餐点分类", "https://hannunpyo.com/zh-tw/onepiece/recipes/", "firsthand_gameplay", "各类菜、餐点属性、客人食用条件", "不用任何烹调方法"),
    reference("SETS", "Grand Gourmet 实机套餐面板记录", "https://grandgourmet.org/guide/best-set-menus/", "firsthand_gameplay", "套餐四格、认可印章、金额与美味度分开、桌面装饰", "具体数值随配方进度"),
    reference("MAP", "Hannunpyo 外出和海域记录", "https://hannunpyo.com/zh-tw/onepiece/voyage/", "firsthand_gameplay", "海域逐步开放、探索地点、发现进度、食材和人物", "后段仅替代"),
    reference("ROLE", "YamatAbode 按游戏面板并结合实玩问答", "https://yamatabode.com/blog-entry-3101.html", "firsthand_gameplay", "海报、会合、成员休息室和店内分工、客人成为粉丝", "不用站外外观与缩写"),
    reference("BLD", "Hannunpyo 船内设施与休息室记录", "https://hannunpyo.com/zh-tw/onepiece/build/", "firsthand_gameplay", "场内装修、区域扩展、休息室解锁", "不当作真实造船"),
    reference("WISH", "Hannunpyo 客人愿望和礼物实记", "https://hannunpyo.com/zh-tw/onepiece/requests/", "firsthand_gameplay", "个人愿望、菜品、店铺设施、礼物", "不要求遇到某位随机顾客"),
    reference("TEXT", "发行方 1.0.7 更新说明", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114035970", "official_documentation", "正式版特定台词可切自动播放", "只适用于支持该设定的台词"),
    reference("PLOT", "Hannunpyo 章节与人物流程", "https://hannunpyo.com/zh-tw/onepiece/story/", "firsthand_gameplay", "开店、草帽一伙、安排会合、早期风车村、芭拉蒂对手", "不将动画相关段落算本篇剧情"),
    reference("YOUTIAO", "开罗中文实机指南", "https://kairo.youtiaoyouxi.top/games/one-piece-grand-gourmet/index.html", "community_reference", "初期风车村、开店目标、玩法面板与布局", "资料附实机图，来自动画或未经交叉的数值不采用"),
]


SLOTS = [
    ("开业前的第一件事", "开业准备与第一个经营目标", [
        ("小船还没开业，第一道主菜和餐桌都没准备好。你先忙哪边？", "STORE BASIC YOUTIAO",
         [("找山智开发主菜", "i"), ("把开店要用的桌子摆好", "q")]),
        ("玩家的店刚取好名字。看着空船舱，你打算先做什么？", "STORE BASIC PLOT",
         [("先定下来第一道招牌菜", "i"), ("先给来吃饭的客人留座", "o")]),
        ("第一趟航程已经能走，船上也能添些装饰。现在做哪件？", "STORE MAP BLD",
         [("去新的外出地点看看", "w"), ("装修芭拉蒂2号店", "a")]),
    ]),
    ("客人各有所好", "先顾菜单还是跟店内的人打交道", [
        ("刚有客人进店。他对一道菜有偏好，店里也有他想用的设施。你先顾哪边？", "STORE WISH BASIC",
         [("把他想吃的加进菜单", "q"), ("先摆他想用的设施", "o")]),
        ("今天进店的人不少。你先翻哪页？", "BASIC WISH",
         [("看愿望列表，找一件能帮忙的事", "o"), ("看航海日志，看看客人见面说了什么", "s")]),
        ("有位客人快成粉丝了。你现在既能送东西，也能把他爱吃的做好端上去。你选什么？", "STORE WISH ROLE",
         [("挑一份他喜欢的礼物", "o"), ("上他爱吃的菜", "b")]),
    ]),
    ("配出一桌吃的", "套餐结构和看重的反馈", [
        ("有主菜了，副菜、甜点和饮料都还能调。你会怎么搭第一份套餐？", "STORE BASIC SETS",
         [("先用手头菜把四格填上", "f"), ("围着主菜挑合适的三样", "b")]),
        ("套餐的价格和美味度分开显示。两份各有一项高，你先研究哪份？", "SETS YOUTIAO",
         [("价格高的，看看营业额", "y"), ("更美味的，看看还能怎么调", "i")]),
        ("两份套餐都能端上桌，一份四道菜都拿了同一人的认可，另一份是你自己想凑的。今天上一份，你选哪份？", "SETS BASIC",
         [("认可印章齐的那份", "k"), ("自己搭的那份", "i")]),
    ]),
    ("厨房里的第一轮调整", "研发的组合和先做的短任务", [
        ("山智那边能开发新菜。你准备用哪种办法选食材？", "STORE BASIC",
         [("按角色刚提到的点子选", "o"), ("点一份没这样搭过的组合试试", "i")]),
        ("新主菜有材料，套餐也还差一道甜点。厨房有空，你先做什么？", "STORE BASIC SETS",
         [("先出新主菜", "g"), ("把甜点补上，餐盘能上齐", "q")]),
        ("研究一道新菜前，要挑灵感和食材。你先翻哪块？", "STORE YOUTIAO",
         [("先看看有哪些角色点子", "o"), ("先看现有食材能配出什么", "b")]),
    ]),
    ("船上那几块地方", "动线建设和文化主题", [
        ("开店后拿到新桌子和新装饰。先动一家店里哪块？", "STORE BLD BASIC",
         [("给堂食多添几个座位", "y"), ("围着现有桌子布置一圈", "a")]),
        ("船上只剩一小片空地。你是先放服务用的设施，还是给客人留个好看的角落？", "BLD STORE",
         [("放用得上的设施", "y"), ("搭个有主题的角落", "a")]),
        ("蛋糕岛风和艾格赫德风家具都拿到了。先用哪种办法摆？", "STORE BLD",
         [("先摆一片同主题的家具", "a"), ("两种都试几件，看看放在一起的样子", "i")]),
    ]),
    ("海图还有地方能去", "探索去向和章节资源", [
        ("风车村刚能去，店里也可以继续备餐。你先做什么？", "MAP YOUTIAO PLOT",
         [("先出门看看风车村", "w"), ("在店里多开发一道菜再走", "q")]),
        ("海图上一个地点还有发现没补，另一个刚亮出来。你往哪走？", "MAP",
         [("回旧地点把发现补齐", "c"), ("去刚亮的地点", "w")]),
        ("一趟外出能碰上不同东西。缺食材，但你也想认认新客人，你先往哪边跑？", "MAP STORE WISH",
         [("去能补食材的地方", "q"), ("找有新人物线索的地方", "o")]),
    ]),
    ("草帽伙伴的加入", "自己管店或先展开伙伴功能", [
        ("店里刚拿到伙伴海报，还有几项开业目标没做。你留一步先做什么？", "ROLE BASIC YOUTIAO",
         [("贴海报，听听客人有没有线索", "o"), ("先补一项眼前的经营目标", "q")]),
        ("成员回来后有自己的休息室可建。船上现在要整理，你先清出哪种空间？", "ROLE BLD",
         [("留地建伙伴的休息室", "g"), ("留地给店里添桌", "y")]),
        ("厨房和外场都缺人，手头有擅长做菜的伙伴，也有能上前台的角色。先确定哪边？", "BASIC ROLE",
         [("先把会做菜的排进厨房", "y"), ("先让外场有人管客人", "o")]),
    ]),
    ("菜单点开便能做的事", "速度、控制、管理的即时偏好", [
        ("船上刚有些新进展。做下一件事前，你会先开哪个菜单？", "BASIC",
         [("开经营菜单，看下一个目标", "q"), ("翻客人记录，补一段对话", "s")]),
        ("有一段台词能自动播放。轮到你看这段，你喜欢怎么播？", "TEXT PLOT",
         [("让句子自动往下走", "f"), ("关自动，自己按下一句", "s")]),
        ("开业后的第一批贝里已经到账。今天有空，你想先怎么用店里的资源？", "BASIC STORE BLD",
         [("添一件客人能用的东西", "o"), ("先升级这艘船上的布置", "a")]),
    ]),
    ("记得小船是什么样", "回顾不同的开门瞬间", [
        ("第一次在芭拉蒂2号店开门，你更记得什么？", "STORE BASIC",
         [("客人终于开始往船上走", "o"), ("第一道做好的主菜能端出去了", "b")]),
        ("第一次去风车村后，你更惦记什么？", "PLOT MAP YOUTIAO",
         [("那里会碰到什么新角色", "o"), ("带回的东西还能用来做什么菜", "b")]),
        ("给海上餐厅起名时，你对什么更有印象？", "PLOT YOUTIAO",
         [("屏幕上终于挂了自己取的店名", "r"), ("取完名字就能开始张罗第一道菜", "g")]),
    ]),
    ("看得见的经营变化", "回顾客人、舒适度和设施关系", [
        ("有客人在店里吃完饭、用完设施。最容易让你多看一眼的是什么？", "BASIC WISH",
         [("他们对店的喜欢又涨了", "f"), ("他们还有哪个心愿能做", "o")]),
        ("把新家具摆到桌边后，你更留意什么？", "BLD BASIC",
         [("整片座位看着顺眼了", "a"), ("这几桌的舒适度变了多少", "y")]),
        ("客人有机会成粉丝以后，哪一幕更对你胃口？", "STORE WISH ROLE",
         [("熟面孔又来船上吃饭", "o"), ("有人喜欢上你挑的那道菜", "b")]),
    ]),
    ("这盘东西有自己的样子", "回顾料理反馈和原作视觉梗", [
        ("山智第一次拉你一起研究菜。你玩完容易记住哪一块？", "STORE YOUTIAO",
         [("有角色提出了个挺怪的点子", "s"), ("点完食材端出成品那一下", "f")]),
        ("你第一次把主菜、配菜、甜点和饮料摆在一起。先注意什么？", "STORE SETS BASIC",
         [("四道菜放一块好不好看", "a"), ("一整份套餐计了多少钱", "y")]),
        ("试过原作里会出现的菜之后，你聊起它更愿意讲哪件事？", "STORE FOOD",
         [("在店里正好认出那道菜", "s"), ("把它放到哪份套餐里了", "b")]),
    ]),
    ("出门与回店", "回顾船上人情、海域目标和餐厅成品", [
        ("一趟普通外出结束，屏幕放出这次的收获。你先翻什么？", "MAP BASIC",
         [("看会不会有新面孔来店", "o"), ("看看多了哪些材料和物品", "c")]),
        ("船移到下一片海域后，哪种变化最容易让你记住那一段？", "MAP STORE BASIC",
         [("有一批以前没见过的顾客", "o"), ("又多了几处能去看看的地点", "w")]),
        ("你回到那艘小船，发现在菜和家具上添了不少东西。你先想给人看什么？", "STORE BASIC BLD",
         [("我亲手搭出来的一份套餐", "b"), ("我在海上摆出来的一间店", "a")]),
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
            'interpretation_boundary': "只写芭拉蒂2号店在本 App 已发布的开店、配餐、布局、客人、成员和航海经历。设定指向实际游戏内选择，不采用漫画、动画或移动版独有的事件。后开设施始终有前期替换。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.one-piece-grand-gourmet", "ONE PIECE 海洋盛宴", ["steam-3905010"],
    "Steam App 3905010 为 Kairosoft 开发、Bandai Namco Entertainment 发行的《ONE PIECE 海洋盛宴》简中 Windows 单人买断版。官方 Steam 商店列 2026-10-22；亚洲发行公告按当地日期列 10-23。2026-12-01 核到 Windows 公开 1.1.3（Build 26565595）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("官方简中使用芭拉蒂2号店和山智。部分资料采用台版词形，面向玩家改写成口语，避免把社区别名当菜单。",
           "餐饮选择都是游戏面板上的动作。食材取回、菜单数值、客户达成与场景印象是不同判据。",),
)]
