"""Pratfall in-game park, procedural caves, and rescue records.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'PRFT_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("steam", "Steam 中文商店｜掘地求狗",
           "https://store.steampowered.com/app/4244510/?l=schinese",
           "身份、Windows、合作及单人、随机生成洞穴、救狗目标、发光棒和虚构魔豆。",
           "只取原生 PC 本体。商店各地区的在线人数摘要有版本差异。"),
    source("launch", "Quad Head 发布稿｜Pratfall 首发",
           "https://www.gamespress.com/en-US/Chaotic-Co-op-Cave-Adventure-Pratfall-Out-Now-on-Steam",
           "首发即有 Dirt Cave、Ice Cave、Lava Cave，程序生成洞穴、单人及周挑战、外观。",
           "以文中正式 Windows 首发功能为准。"),
    source("achieve", "Steam 游戏成就｜Pratfall",
           "https://steamcommunity.com/achievements/4244510",
           "三种洞的抵达、普通模式救到狗、发光棒、泡沫、多人接住角色、包裹数、挖洞累计、周挑战和满级救援记录。",
           "用明确成就触发条件，不把成就题做成攻略。"),
    source("gumball", "Quad Head｜Gumballs & Glory 更新",
           "https://store.steampowered.com/news/app/4244510/view/696514211055927942",
           "公园工地选择挑战或救援、按颜色换装和保存外观、救援等级。",
           "以 2026 年 6 月公布的游戏改动为限，不引用后续游戏未实装内容。"),
    source("news", "Quad Head｜Parks & Recreation、Beans & Gadgets 更新",
           "https://steamcommunity.com/app/4244510/allnews/",
           "公园球场、玩具和衣服、口袋气泡、包裹自动打开、返回公园提示及工具外观。",
           "不同月份的正式更新各自对应其功能，联机依可用性和历史体验。"),
    source("access", "Steam English｜Pratfall 辅助功能",
           "https://store.steampowered.com/app/4244510/Pratfall/?l=english",
           "镜头舒适度、文字可读性、完整按键重映射及手柄支持。",
           "有适合习惯的界面选项即可，不承诺特定硬件和软件组合。"),
]


GROUPS = [
    ("公园里先做什么", "比较先看目标、熟悉入口或自由摆弄的选择", [
        ("狗公园出发", "刚到狗公园，你想先去哪？",
         [("直接进洞找狗", "q"), ("关心公园里还有什么，先逛一圈", "w")], "steam"),
        ("工地的模式入口", "公园工地能选救援和挑战。第一次看见入口，你先点哪个？",
         [("开一局救援，先熟悉找狗", "pace_flexible"), ("进当期挑战，看看自己能走多远", "k")], "gumball"),
        ("公园球场", "回公园路过球场，还没开下一局。你会做什么？",
         [("进去玩会儿球", "i"), ("绕过去，再进洞找狗", "q")], "news"),
    ]),
    ("泥土洞的空当", "测量方向、收集与自定路线的取舍", [
        ("泥土洞岔路", "泥土洞眼前分两路，一边露出个包裹，另一边还没去过。你先走哪边？",
         [("先去开包裹", "c"), ("先看没走过的那条", "w")], "launch"),
        ("洞里第一根发光棒", "包里第一次开出发光棒，身边这块地方还看得清。你怎么用？",
         [("现在就用，想看它亮起来", "i"), ("先留着，换个场景再看", "pace_flexible")], "achieve"),
        ("本局包裹", "这趟已经开了不少包裹，又看见一个。你会怎么安排？",
         [("拐过去再开一个，想看能开多少", "c"), ("顺原来的路接着找狗", "q")], "achieve"),
    ]),
    ("换了一轮洞", "用生成地形和不同洞窟区分探索与熟悉感", [
        ("新一局的泥土洞", "新一局还是泥土洞，布局已经换了。你想怎么逛？",
         [("先找跟上一局相似的地方", "navigation_information_review"), ("沿着眼前的新岔路走", "w")], "launch"),
        ("第一次看到冰洞", "第一次走到冰洞，你会做什么？",
         [("停下来看看冰洞和泥土洞有什么分别", "a"), ("看一眼就接着找狗", "q")], "launch"),
        ("到了熔岩洞", "这一局终于走到熔岩洞，你会把注意力放在哪？",
         [("看看还没见过的洞里景象", "w"), ("继续这趟救援，先找到狗", "q")], "launch"),
    ]),
    ("把包裹和道具放哪里", "比较物件好奇心、当局试验及进度", [
        ("葡萄汁和本局成就", "这一局捡到了几次葡萄汁。你会特意去做葡萄汁成就吗？",
         [("会，想试试能不能在一局里凑齐", "c"), ("随缘，看到什么就玩什么", "pace_flexible")], "achieve"),
        ("第一次拿到魔豆", "包裹里遇到一颗魔豆。还有时间，你打算怎么做？",
         [("先在游戏里看看魔豆会出现什么效果", "i"), ("先带着它，接着过眼前这段", "q")], "steam"),
        ("包裹自动打开", "更多包裹可以自动打开了。你会怎么设？",
         [("打开，边走边拿东西", "systems_builder"), ("保留自己开，想看每个包裹开出了什么", "c")], "news"),
    ]),
    ("发现外观与舒服的界面", "选装扮、自由试验或保存下次继续", [
        ("公园换帽", "回到公园，你有了新的帽子，会马上换吗？",
         [("换上它，下一局就戴着新帽子出发", "a"), ("留着现在这顶，新帽子先收起来", "c")], "launch"),
        ("裤子和鞋的颜色", "衣柜能给裤子和鞋分别选颜色。你怎么搭这身？",
         [("给两件配一套颜色", "a"), ("挑两种平常不会放一起的颜色试试", "i")], "gumball"),
        ("镐头外观", "更新后拿到一款很显眼的镐头外观。你接着干什么？",
         [("带上新外观进下一局看看", "a"), ("继续用原来的，先把救援做完", "q")], "news"),
    ]),
    ("给下一局留什么", "用游戏难度与记录安排行动", [
        ("普通救援后的安排", "在普通模式找到狗之后，你想再做哪件事？",
         [("重新开一局，看新地图长什么样", "w"), ("接着玩自己还没完成的游戏目标", "q")], "achieve"),
        ("救援等级的选择", "公园开了下一级救援。今晚只够玩一局，你会选哪级？",
         [("试刚开的一级，看看多了什么", "t"), ("重玩熟悉那级，看看能不能走得更顺", "f")], "gumball"),
        ("曾经参加的周挑战", "周挑战那一局已经跑完，你还想花几分钟做什么？",
         [("翻翻那期的排名，看自己排在哪", "k"), ("再玩一次，试试比上次更连贯", "f")], "launch"),
    ]),
    ("游戏菜单顺手之后", "比较界面设置、舒适程度与连续游戏的偏向", [
        ("文字和镜头", "洞里的字看着费劲，画面也有点晃。你先调哪项？",
         [("把字调到一眼能看清", "management_status_review"), ("先把镜头调得看着舒服一点", "pace_flexible")], "access"),
        ("手柄与改键", "游戏认出手柄，你现在也能重设键位。下一局怎么开？",
         [("接手柄试一局，看看手感", "creative_edit_trial"), ("用熟悉的那套，先打完这一次救援", "q")], "access"),
        ("返回公园的提醒", "菜单提醒你确认要不要回公园。眼下这局还没找到狗，你会怎么选？",
         [("返回，今天先玩到这里", "pace_flexible"), ("继续跑这局，再看看能走到哪", "t")], "news"),
    ]),
    ("遇到一个有意思的东西", "测做正事和尝试虚构道具时的偏好", [
        ("泥土洞出口前", "第一次到过泥土洞的深处，还有一个岔口没走。你会怎么安排？",
         [("继续走现在这条，想把这趟救援做完", "q"), ("拐过去看看那边是什么样", "w")], "launch"),
        ("游戏里的泡沫", "第一次看见泡沫接住游戏角色，你会接着做什么？",
         [("再试一下，想看看泡沫动画会不会一样", "i"), ("回头找下一块没去过的地方", "w")], "achieve"),
        ("被雕像复活", "这一局，雕像刚把你的角色复活。你打算怎么接着玩？",
         [("回到刚才那条路，把没走完的地方走完", "f"), ("试条新路，看看这回会遇到什么", "w")], "achieve"),
    ]),
    ("洞穴里的记忆", "回想环境、结果和自己作决定的感受", [
        ("头一回找到狗", "回想第一次在普通模式找到狗，哪一刻最让你记住？",
         [("终于碰见要找的那只狗", "q"), ("回想起来才发现，自己绕了好多没见过的地方", "w")], "achieve"),
        ("三种洞的印象", "想起泥土洞、冰洞和熔岩洞，你是靠什么把它们分开的？",
         [("记住每个地方的颜色和画面", "a"), ("记住自己在那一趟碰过哪些岔路", "navigation_information_review")], "launch"),
        ("再次经过泥土洞", "你后来又见到泥土洞时，最喜欢哪一点？",
         [("一眼认出来是熟悉的地方", "h"), ("每一局能看到不同的走向", "w")], "launch"),
    ]),
    ("动画和公园的笑点", "回顾虚构小物件、动作与朋友制造的乐趣", [
        ("泡泡罩住角色", "用过口袋气泡的话，你怀念哪一部分？",
         [("一下被泡泡包住的画面", "a"), ("忍不住捣鼓一会儿，看它会发生什么", "i")], "news"),
        ("同伴接住角色", "玩过联机的话，朋友接住你的角色时，好玩在哪？",
         [("两个人正好接上了，很有默契", "o"), ("画面突然变得很好笑", "i")], "achieve"),
        ("换好衣服回公园", "试过保存公园里的穿搭之后，哪种开心最常出现？",
         [("下次开游戏还认得出这身搭配", "a"), ("又能换个自己没搭过的样子", "i")], "gumball"),
    ]),
    ("成就带来的满足", "回顾具体游戏记录以及任务完成方式", [
        ("泥土洞累计距离", "看到挖洞距离累计上去，你觉得哪件事更有意思？",
         [("发现自己不知不觉玩了这么多趟", "game_recording"), ("想看距离再多一点能开什么成就", "k")], "achieve"),
        ("同一局大量包裹", "回想开了很多包裹的那一局，最记得什么？",
         [("一路遇到各种以前没见过的东西", "c"), ("终于接近成就要求的包裹数", "k")], "achieve"),
        ("完成一次挑战", "想起你打过的周挑战，什么会让那局有印象？",
         [("跟普通救狗不一样，那一次的变化", "w"), ("结束之后能回看自己的表现", "f")], "launch"),
    ]),
    ("会为哪部分再回来", "回想重开的动机，涵盖本体单人和可选更新", [
        ("狗公园和洞口", "想再开《掘地求狗》的时候，你比较想念什么？",
         [("在公园里呆一会儿，照自己的节奏逛", "h"), ("再进新生成的洞，看这次往哪走", "w")], "steam"),
        ("再挑战救援等级", "回想你玩过的几级救援，最愿意重玩的是哪种？",
         [("已经跑过，知道自己哪些地方比上次更顺的那级", "f"), ("刚解锁，几乎没见过里面内容的那级", "t")], "gumball"),
        ("随身物件的感觉", "原本只是来找狗，后来哪种小事让你更想重玩？",
         [("攒了几种自己喜欢的帽子，下次换着戴", "a"), ("总能开出小物件，顺手看它在游戏里好不好玩", "i")], "launch"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'PRFTS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'PRFT_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只采游戏内生成洞穴、虚构道具、角色动画、公园换装、游戏任务及成就记录。联机只供已体验回想，不依赖当前玩家数。周挑战用确实玩过的期次。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="pratfallsteam", title="掘地求狗", game_ids=["steam-4244510"],
    scope="Quad Head 的 Steam 正式原生 Windows 版 Pratfall，中文商店名《掘地求狗》，2026 年 4 月 20 日发行。以本体普通单人救狗为主。名次、更新加入的公园内容、救援等级和联机体验放入可更换情境。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "衣柜记忆、球场、口袋气泡和包裹自动打开是在售 Windows 版发布后陆续加入的内容，题面用作替换或明确开放条件。",
        "《掘地求狗》是 Steam 简体中文商店标题，发行最初的英文名为 Pratfall。泥土洞、冰洞、熔岩洞用来说明已证实的 Dirt Cave、Ice Cave、Lava Cave，不声称为客户端三种洞的精确译名。",
        "保留普通模式可单人完成的救狗流程。仅一项可更换回顾涉及与朋友玩过的动画，不给在线上限。",
    ],
    modes=[dict(id='default', label="掘地求狗 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
