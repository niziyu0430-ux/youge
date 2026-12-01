"""骑兵冲突·三国争霸 Steam Windows 本体独立问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'QBCT_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam Windows 简中正式商店",
           "https://store.steampowered.com/app/3349670/Cavalry_ChargeThree_Kingdoms/?l=schinese",
           "开发发行均为成都六道无鱼，列明 Windows 客户端与简中 UI，公开商品、城池升级和研究等。",
           "同 Steam 条目的 Windows 产品范围，排除移动单端与启动模拟器。"),
    source("STUDIO", "开发团队正式版与试玩的公告",
           "https://www.taptap.io/es/post/8964466",
           "六道无鱼称本作为 Unity 自研，明确区分 Steam 独立本体和 Demo，提及 Steam 和移动数据互通的边界。",
           "只用发行与版本证据，不采用付费、区服、账号要求。"),
    source("ESTATE", "PC 封地和设施的简中官方实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3349670/ss_04a3f96b96207de3a52ab96367b873fc0a72b4e6.1920x1080.jpg?t=1774257839",
           "可见官邸、驿馆、演武场、资源总览，以及任务、国家、仓库、征战、英雄、世界快捷入口。",
           "用于城市视听和菜单，不假定设施等级门槛或实际奖励。"),
    source("WORLD", "PC 世界大地图与民情的简中官方实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3349670/ss_47f289904641e950544bbbe77947f3f2fa0fafc8.1920x1080.jpg?t=1774257839",
           "标有临川、柴桑、庐陵、豫章、江夏和鄱阳等，带新民情图形、农田/矿场/林场/港口标识、底部临川任务、右侧英雄状态和小图。",
           "不假设当前服务器的地图归属、人力和限时内容。"),
    source("COUNTRY", "PC 国家页国力小图官方实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3349670/ss_4eb1ce2a65105d551aaae58f5d0d24fbb7a00250.1920x1080.jpg?t=1774257839",
           "国家页有官职、仓库、任务、异邦来访、国力等标签；国力页三面魏蜀吴旗，下方各有分类型城市数字。",
           "仅比较虚构地图阅读、官职、仓库和任务。"),
    source("GUAN", "PC 关羽属性页官方实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3349670/ss_7315aed30804c4b2aeb4fe2a9273bae9c0798bd9.1920x1080.jpg?t=1774257839",
           "属性页显示武力、智力、魅力和统御，等级、经验、星点、碎片，升级、突破与各页签；关羽图为绿衣、金护肩。",
           "只问 UI 操作或养成时间，不写现实用法、装备购买及强化公式。"),
    source("FATE", "PC 诸葛亮宿命示例官方实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3349670/ss_2bdf8c31e65d5909ec29ff20779318e8dabf1bfb.1920x1080.jpg?t=1774257839",
           "点宿命可见诸葛亮中央头像、关羽、黄月英和周瑜头像，通过亮线或灰线显示状态，底部有说明。",
           "只问人物关系和显示，不推测每人的固定需求或掉落。"),
    source("TREASURE", "PC 郭嘉宝物页官方实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3349670/ss_0c688d404e723c908167ef014883e18107348e3a.1920x1080.jpg?t=1774257839",
           "在郭嘉页面宝物页签内，叶片环绕太极图案，含坐骑、宝典、令符、奇珍和珍宝阁入口。",
           "只用藏品和布局，不讨论购买、概率、外价及玩法伤害。"),
    source("LIST", "PC 英雄名单官方实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3349670/ss_795331d63495d8fa0875e28cfe13b4ee5cae9641.1920x1080.jpg?t=1774257839",
           "已招募、未招募、前往驿馆、多个筛选栏。页内可见带新标的姜维、荀彧、黄月英等，以及关羽、华佗、郭嘉。",
           "看卡、切页与筛选均为虚构。具体获取、角色名单和出现条件随玩家而异。"),
]


GROUPS = [
    ("从封地出门", "选择跟任务还是先看城内设施", [
        ("驿馆和官邸", "回到封地就看见官邸和下面的驿馆。你先点哪儿？",
         [("官邸，看看当前的等级", "g"), ("驿馆，看看这里还有什么内容", "w")], "ESTATE"),
        ("当天的临川民情", "底下还挂着临川民情，封地事也没办。你先做什么？",
         [("点任务，先接上临川这一步", "q"), ("留在封地，先整理手头的物资", "y")], "ESTATE WORLD"),
        ("门口资源总览", "刚进封地还有几分钟，你通常先去哪儿？",
         [("看资源总览，弄明白几项余额", "management_status_review"), ("点世界，回上次看过的城旁", "w")], "ESTATE WORLD"),
    ]),
    ("任务栏和地图感叹号", "界面多个游玩入口里先追眼前目标或涉猎事件", [
        ("柴桑和临川", "柴桑亮了“新民情”，底栏还指着临川。你先去哪个？",
         [("先点柴桑，看看刚出来的事", "w"), ("先办掉临川，照底栏进度走", "q")], "WORLD"),
        ("庐陵的新民情", "庐陵城上亮了感叹号。你怎么接？",
         [("直接点城上的提示看看", "w"), ("先开任务列表，对一眼自己在办什么", "q")], "WORLD ESTATE"),
        ("有名的城在湖边", "世界图上江夏和鄱阳之间是大片水面。你怎么逛下去？",
         [("沿着水边继续认城和港口", "w"), ("找底栏任务指的城，一步步去办", "q")], "WORLD"),
    ]),
    ("国力页怎么看", "用全图与分类统计整理信息", [
        ("三面旗底下", "国力页上图下表，你先看哪一块？",
         [("看上面三个颜色块各在什么位置", "navigation_information_review"), ("看下面的县城和郡城数，说得更明白", "management_status_review")], "COUNTRY"),
        ("国家页切标签", "国家页现在停在“国力”，手头有一点空档。你会去哪页？",
         [("点“官职”，看看自己的位置", "k"), ("点“任务”，接下来还有事可做吗", "q")], "COUNTRY"),
        ("国力的样子", "三国的城旗和数量都看过了，你接下来更想做什么？",
         [("回世界图，把一处熟悉的城对应上", "w"), ("在表里继续比各类城的数量", "y")], "COUNTRY WORLD"),
    ]),
    ("英雄列表怎么翻", "在培养已有人物或了解其他角色之间选", [
        ("已招募和未招募", "打开英雄页，你会留在哪个栏目？",
         [("留在已招募，看看现在队里有谁", "management_status_review"), ("翻到未招募，认几个没见过的人", "c")], "LIST"),
        ("黄月英和姜维标了新", "英雄列表里几张牌带着“新”。你会怎么翻？",
         [("挨着点开，看看这些新来的角色", "c"), ("先看一直在培养的那个人有没有变化", "g")], "LIST GUAN"),
        ("从巾帼标签进去", "想在长名单里找黄月英，你通常怎么找？",
         [("先用下方“巾帼”筛一轮", "y"), ("按脸找她，顺便翻翻附近的人", "w")], "LIST FATE"),
    ]),
    ("属性页换什么", "可用角色属性和升级反馈中的虚构养成", [
        ("关羽有了升级机会", "关羽的属性页能点升级，这次你想怎么用材料？",
         [("现在升上去，看看属性变化", "g"), ("材料先留着，看看下一位英雄要不要用", "y")], "GUAN LIST"),
        ("人物经验满条", "常用英雄的经验条满了，但还没看过他的宝物页。先做什么？",
         [("先解决经验条，再去做其他事", "g"), ("先点宝物，看看还有哪些位置", "c")], "GUAN TREASURE"),
        ("角色下边一排签", "人物的属性和技能标签都能点，你第一次打开先看什么？",
         [("先扫一遍属性，大概认清这个人", "management_status_review"), ("先开技能页，看看他有什么特别的", "b")], "GUAN PC"),
    ]),
    ("顺着宿命图找人", "关注角色关联或游戏里未满项目", [
        ("诸葛亮连着黄月英", "诸葛亮的宿命页连着黄月英，你接着看什么？",
         [("读完这组人的关联说明", "s"), ("看哪些连线已经亮、哪些还没亮", "c")], "FATE"),
        ("周瑜还是灰的", "宿命图上周瑜头像是灰的。你想先处理什么？",
         [("看看这个灰头像是怎么连到中间的", "c"), ("回英雄页，先照顾自己已有的人", "g")], "FATE LIST"),
        ("从大头头像进角色", "在已招募里点到熟人，详情页有“属性”和“宿命”。你先看哪个？",
         [("进属性，先看自己的培养进度", "g"), ("进宿命，看看哪个人会与他连起来", "s")], "FATE GUAN LIST"),
    ]),
    ("宝物页怎么逛", "收藏品外观与角色整理", [
        ("郭嘉的宝物围一圈", "郭嘉的宝物围着太极图。你想先点哪儿？",
         [("点亮出来的宝典，看看道具画成什么样", "a"), ("去珍宝阁，先看看还有其他什么", "c")], "TREASURE"),
        ("刚拿到一件游戏宝物", "整理英雄时发现一件新宝物。你拿来做什么？",
         [("先在宝物页给常用的英雄看看能不能放", "b"), ("先去珍宝阁认清它是哪一类", "c")], "TREASURE LIST"),
        ("宝物和立绘抢眼", "英雄页同时能看立绘和宝物，你打算留在哪里？",
         [("留在宝物页逛坐骑和奇珍", "c"), ("切回英雄列表，多翻两个人的立绘", "a")], "TREASURE LIST"),
    ]),
    ("结束前的城市杂事", "安排虚构任务、设施和库存的最后几分钟", [
        ("官邸之后再去哪", "封地的官邸看过了，你还留几分钟干什么？",
         [("回世界图，看地图上有没有熟城", "w"), ("打开仓库，最后理一下虚拟资源", "y")], "ESTATE WORLD"),
        ("豫章旁边几个生产点", "豫章边上能看到农田和林场。你先做什么？",
         [("沿城外多看看这些地产分布", "w"), ("切回封地看资源，先知道现在都有多少", "management_status_review")], "WORLD ESTATE"),
        ("国家任务放到明天", "国家页里任务没清完。你想先给这一段画个什么句号？",
         [("把手头最接近结尾的任务接着做完", "q"), ("先去英雄页看培养，任务留到下次", "g")], "COUNTRY LIST"),
    ]),
    ("连城大图留下的印象", "回顾地图细节、视野和颜色区分", [
        ("柴桑和豫章的地标", "回想世界图，你更记得柴桑一带的什么？",
         [("水面、城楼和一块块林场", "a"), ("能顺着城名认出豫章和临川的位置", "w")], "WORLD"),
        ("封地那座金顶", "封地画面里，你最先想起什么？",
         [("官邸的金顶和旁边的水流", "a"), ("每座建筑都有自己的用途和等级", "y")], "ESTATE"),
        ("国力小图的三色", "你回忆国力页，哪点印象更深？",
         [("魏蜀吴的三面旗和三块颜色", "a"), ("每个国家同一套城池类别，方便对着看", "management_status_review")], "COUNTRY"),
    ]),
    ("人物图好记的地方", "回想最鲜明的造型、角色关连和进度", [
        ("关羽的那张图", "关羽这页，什么让你记得更久？",
         [("长髯、绿衣和很显眼的金护肩", "a"), ("自己确实把他的等级一点点升上去了", "g")], "GUAN"),
        ("宿命图的连线", "想起诸葛亮那张宿命图，最有意思的是哪点？",
         [("人物名字一下就被串到一起", "s"), ("头像一灰一亮，能看懂自己差哪步", "f")], "FATE"),
        ("翻了好几张英雄卡", "英雄名单翻到后来，哪点更吸引你？",
         [("原本不太熟的面孔渐渐攒起来", "c"), ("发现几个老熟人都画成了我记得的样子", "r")], "LIST"),
    ]),
    ("物件与一段进度", "回顾游戏特有收藏视觉和任务回馈", [
        ("武帝墨宝", "在宝物页看见过武帝墨宝的话，哪点更好记？",
         [("摊开的字页，被放进一整套金色图案里", "a"), ("宝典放在自己的位置，和其他类别一眼分开", "y")], "TREASURE"),
        ("一次民情完成", "办完一个城的民情，最让你有完成感的是什么？",
         [("地图上一个待办点可以放下了", "q"), ("跟着城镇的小事认识了这个地方", "s")], "WORLD"),
        ("刚出现在名单里的人", "第一次看到角色卡上那个“新”，印象是什么？",
         [("又有个新面孔能慢慢培养", "g"), ("想把相关的几个自己喜欢的人也找出来", "c")], "LIST FATE"),
    ]),
    ("封地和世界之间", "回顾界面切换与游玩节奏", [
        ("从封地切到城图", "回想“世界”和“封地”来回切的体验，哪点更合你胃口？",
         [("可以从建筑和仓库里慢慢收拾自己的一块地", "y"), ("推开封地就有一连串城名可以认", "w")], "ESTATE WORLD"),
        ("资源和任务都可以先放下", "想起这作玩得最顺的一次，你记得的是什么？",
         [("查完资源再回世界，事情理得清楚", "management_status_review"), ("顺着一条任务把几个城认识了一遍", "q")], "ESTATE WORLD"),
        ("城图上的彩色标记", "回想世界图右边和上方的各种标记，你更依靠哪一块？",
         [("右上小图让我回去更好找位置", "navigation_information_review"), ("城上的“新民情”提醒我还有新东西可看", "w")], "WORLD"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'QBCTS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'QBCT_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="仅解释在虚构城图、任务、收藏和角色资料里的个人游玩偏好。题面不涉现实交易、战争方式及当前服务。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="cavalrychargesteam", title="骑兵冲突·三国争霸", game_ids=["steam-3349670"],
    scope="成都六道无鱼科技 Steam 3349670 正式公开 Windows 本体，按已在 PC 端看到的简中界面作答。跨端共用账号不作为选题所需，题内不要求任何当下在线状态。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Cavalry Charge·Three Kingdoms 为同一条目的英文名。Steam 正式 app 于 2024-12-15 UTC 发行，商店受地区显示前一日。商品说明保留早期先行测试文字，开发团队也独立区分 Steam 正式本体与试玩。",
        "题材集中封地／世界按钮、临川等民情提示、国力子页、英雄和宝物子面板。从未入同服务器、无特定阵营进度或未收齐同名人物时可换。",
    ],
    modes=[dict(id='default', label="骑兵冲突·三国争霸 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
