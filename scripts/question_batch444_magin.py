"""魔忌 - Magin Steam Windows 正式本体逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'MAGIN_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Daedalic Steam 简中正式本体",
           "https://store.steampowered.com/app/1205270/_/?l=schinese",
           "2026 年 4 月 29 日正式发售、简中 Windows；艾斯特、托伦，精华随欲望和恐惧而变；调查道具、分支叙事和情绪影响。",
           "Steam App 1205270 正式本体"),
    source("WORLD", "The Rat Project 官方游戏站",
           "https://www.magin-game.com/",
           "画面是漫画拼格、配音，描写魔法工业和中世纪交错的世界。通过情节选择得到双面精华牌；探索时可先读环境或先找人对话。",
           "官网内本体机制与具体美术，不使用附加漫画"),
    source("GUIDE", "Daedalic 官方 Steam 卡牌机制说明",
           "https://steamcommunity.com/app/1205270/discussions/0/844004758333206180/",
           "回合行动点用蓝菱形显示；灰牌、橙紫双面精华牌与绿牌；意图在生命栏旁；对手牌可预览，双面可重组；市场 Goofer；地牢主目标后可以退出而不全探。",
           "开发者 Daedalic_Stormskull，关于 Windows 正式版本"),
    source("FAQ", "Daedalic Windows FAQ",
           "https://www.daedalicsupport.com/en/games/magin-the-rat-project-stories/",
           "进地点自动存，牌组可更改；对话影响精华、牌组和之后选择的时间；说明卡牌和状态的实用界面。",
           "Windows PC 正式发行与操作证据"),
    source("PATCH", "开发商 1.3 免费更新及发售公告",
           "https://steamcommunity.com/app/1205270/allnews/",
           "2026 年 9 月的1.3 已提供故事模式和存档模式图标；下水道与堡垒、悬浮卡牌音效和对话泡泡；正式发售于4月29日。",
           "同 App 正式公告"),
    source("ACH", "开发商随 Windows 本体投放的 Steam 成就",
           "https://steamcommunity.com/achievements/1205270",
           "开场准备一份完美早餐，同 Tahon/Orestes 各自意见或交朋友，有收集所有蛋的支线结果。",
           "Steam App 1205270 本体成就"),
    source("RUN", "早期早餐和购物任务实玩",
           "https://www.youtube.com/watch?v=iHccD9CE9zI",
           "Morning Routine、Sarera's Errands、Shopping List 软件试玩记录，以正式版早餐成就交叉核对。",
           "正式发售之后对应本体开场；不提供答案配方", "firsthand"),
]


GROUPS = [
    ("morning", "早期生活情节里的注意点和选择", [
        ("breakfast", "开头准备早餐。做好一份就能接着走，你会怎么做？",
         [("多留一会儿，想把早餐做对", "t"), ("先做一份，再去看后面的故事", "s")], "ACH"),
        ("shoppinglist", "来到 Sarera 的购物差事，先看清单还是先认周围？",
         [("看清单，记住手上要找什么", "q"), ("看这片地方，认认路再找东西", "w")], "RUN"),
        ("smallobject", "托伦身边有能点开的物件。你会怎么继续？",
         [("点开一件，看看这家人平时怎么生活", "r"), ("先跟着眼前的剧情往下走", "s")], "STORE"),
    ]),
    ("talkbranch", "通过实际对白分支决定跟着谁或留什么", [
        ("tahon", "对话里遇到 Tahon，你更愿意怎么选？",
         [("选同意他的一项，看看这段关系会怎么走", "r"), ("照自己的想法选，看看他会怎么回应", "i")], "ACH"),
        ("orpoint", "Orestes 说完自己的看法，出现能回应的选项。你会？",
         [("挑贴近我当时判断的一句", "r"), ("挑让我最想知道后果的一句", "w")], "ACH"),
        ("dialogtime", "对话变成限时提示，精华也会影响时间。你先顾哪个？",
         [("读清楚这几句话在答什么", "p"), ("早点作决定，留住刚才的直觉", "pace_flexible")], "FAQ"),
    ]),
    ("newcards", "在情节获得的精华牌和已有牌组之间取舍", [
        ("orangeandpurple", "第一张橙紫精华牌到手。你先做什么？",
         [("把牌翻两面，弄清一面加一面扣什么", "p"), ("先放进现有牌组，实际打一轮看看", "i")], "GUIDE"),
        ("reassign", "你手里多了几张双面牌，能重新配正反面。怎么改？",
         [("先改一张，让常用的两面配在一起", "b"), ("暂时留原样，把这一套用熟", "t")], "GUIDE"),
        ("greyorgreen", "一次卡牌战后，可以强化灰牌或挑一次性绿牌。你选哪边？",
         [("强化常用灰牌，下回也还用得上", "g"), ("先拿绿牌，想试那次特别效果", "i")], "GUIDE"),
    ]),
    ("turnread", "根据正显示的行动点和意图取舍", [
        ("bluethree", "这回合还剩蓝菱形，手里有两张花费不同的牌。你先看什么？",
         [("先看点数，算算能不能两张都用", "management_status_review"), ("先认牌效果，决定最想用哪张", "b")], "GUIDE"),
        ("shieldicon", "对手意图栏亮了盾牌。你先做什么？",
         [("对照它的牌，看这个标记对应哪张", "p"), ("用熟悉的牌继续，看看效果", "t")], "GUIDE"),
        ("dip", "精华不足，双面牌会扣精华的那一面暂时用不了。你怎么打？",
         [("用能加精华的一面，先把值攒起来", "g"), ("用手里的灰牌，双面牌先留着", "b")], "GUIDE"),
    ]),
    ("beforeencounter", "用可见信息决定调整牌组的幅度", [
        ("inspectdeck", "下一段开始前能看对手牌。你会？",
         [("先翻它的牌再换自己的", "p"), ("带原来那套进去，凭体验判断", "f")], "FAQ"),
        ("marketpreview", "早期市场第一次见到 Goofer。开卡牌战前怎么准备？",
         [("先看他的牌组，找有没有没见过的效果", "p"), ("直接用自己的常用搭配试一轮", "t")], "GUIDE"),
        ("statusbelow", "血条下多了一个没认过的状态。你先做什么？",
         [("悬停读说明，弄清这回还会不会留着", "p"), ("先处理手上最熟的牌，结算后再留意", "f")], "GUIDE"),
    ]),
    ("sceneview", "在场景的可互动处与直接推进之间选择", [
        ("sidepassage", "地牢里剧情要做的事已经做完了。还有岔路，你会？",
         [("再走一条可选路，看看藏了什么", "w"), ("返回剧情，先把这一段接起来", "s")], "GUIDE"),
        ("citymachines", "第一次看见中世纪街景里的精华机器。你先干什么？",
         [("想在附近多看一会儿，看看它怎么画的", "a"), ("跟眼前的人说话，问清这里发生了什么", "r")], "WORLD"),
        ("essencesat", "精华临近上限。这一手你怎么安排？",
         [("先留意状态变化，再决定要不要加满", "management_status_review"), ("想看精华饱和，手上有可用牌就试试", "i")], "GUIDE"),
    ]),
    ("versionchoice", "用实际模式或存档带来的选择控制节奏", [
        ("firstmode", "开新档时，想轻松看托伦和艾斯特的故事。你怎么选？",
         [("进 1.3 加入的故事模式", "s"), ("开普通档，把卡牌也一并练熟", "t")], "PATCH"),
        ("autostop", "换地点时会自动存档。你给这次游玩怎么收尾？",
         [("到新地点存好，就准备歇会儿", "pace_flexible"), ("去了新地点，再看一段新的对话", "s")], "FAQ"),
        ("savingicons", "回来以后发现存档有区分模式的图标。你会怎么选？",
         [("继续上一次已经读到的剧情", "s"), ("按今天想玩的难度挑对应的档", "management_status_review")], "PATCH"),
    ]),
    ("storychoices", "听到对白或收集线索时决定先处理哪一项", [
        ("speechbubble", "漫画对话泡泡出现了，画面里还有别的细节。你看哪边？",
         [("把角色说的这句先读完", "s"), ("多看一眼分镜里的表情和背景", "a")], "PATCH"),
        ("eggs", "路上找到一枚可收集的蛋。接下来还要找吗？",
         [("这片再转一圈，找找下一枚", "c"), ("先记住这里，接着推剧情", "q")], "ACH"),
        ("routeobject", "探索时发现新物件，还没跟旁边人物说话。你先做什么？",
         [("调查物件，找这个地方留下的线索", "p"), ("跟人开口，从他说的事了解这里", "r")], "STORE"),
    ]),
    ("rememberart", "回想漫画讲述中最记得的感官细节", [
        ("panelwhich", "第一次从探索切进漫画分镜，你记住什么？",
         [("画面分成一格格的节奏", "a"), ("人物配音说完一句的语气", "r")], "WORLD"),
        ("colourcards", "想起橙紫精华牌，你更记得哪一点？",
         [("翻面时两边换了颜色", "a"), ("翻过面，才知道同一张能做两件事", "f")], "GUIDE"),
        ("soundcards", "回想一次用鼠标逐张挑牌，哪样更有印象？",
         [("鼠标经过牌时的音效", "a"), ("看每张牌蓝菱形数的节奏", "management_status_review")], "PATCH"),
    ]),
    ("rememberpeople", "回顾两位主角和人物关系", [
        ("storycontrast", "托伦才接触精华，艾斯特早已会用。你更想跟哪条线？",
         [("托伦第一次慢慢明白的过程", "g"), ("艾斯特怎么处理已经纠缠很久的事", "s")], "STORE"),
        ("friendboth", "如果把 Tahon 和 Orestes 都交成朋友，最得意的是什么？",
         [("两个人各有想法，关系都能聊下去", "r"), ("前后几个决定真的把路走到一块", "f")], "ACH"),
        ("breakfastfelt", "回想开场早餐那一段，你更记得什么？",
         [("危险故事之前居然先来了一段日常", "s"), ("自己把早餐完成得多好", "t")], "ACH"),
    ]),
    ("remembercards", "回想构筑和卡牌战里最有进展的一刻", [
        ("readintent", "第一次看懂对方生命栏旁的意图图标，你记住了什么？",
         [("下手之前终于知道对面在准备什么", "p"), ("后来不用每张卡都打开看", "t")], "GUIDE"),
        ("tweakreview", "改过一张双面牌再上场，你觉得哪里变化最大？",
         [("牌的两面用起来更连贯", "b"), ("敢在这场里试原先没用过的牌", "i")], "GUIDE"),
        ("relationshipcard", "发现一个对话选择会影响精华或给牌，你更在意哪件事？",
         [("刚才的选择真的影响到了后面", "s"), ("手里从此多了一种构筑可能", "b")], "FAQ"),
    ]),
    ("rememberworld", "回顾走过地点时愿意再玩一次的原因", [
        ("dungeonend", "回想走完一个可继续探索的地牢，你最惦记什么？",
         [("没走那条岔路里可能有东西", "w"), ("主角在外面接下来会遇见谁", "r")], "GUIDE"),
        ("marketearly", "回想早期市场，哪一点更醒目？",
         [("对手样子和街上的氛围", "a"), ("当时看牌才发觉这部分规则", "f")], "GUIDE"),
        ("smallthing", "调查过几个小物件后，什么最容易留在印象里？",
         [("那件物品让这世界像有人真住着", "r"), ("随手点一下就多一条线索", "c")], "WORLD"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'MAGINS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'MAGIN_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="Steam App 1205270 正式本体与免费 1.3 更新。故事模式题用更新后的版本，排除试玩专属进度和支持者包漫画、专属特效、原声或菜单。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="maginsteam", title="魔忌 - Magin", game_ids=["steam-1205270"],
    scope="The Rat Project 开发的 Windows 正式单人本体，Steam 简中名《魔忌 - Magin》，官方剧情全称《魔忌：穷鼠啮狸》。覆盖两位主角、早期调查和正式版双面精华牌。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "两个主角由情节推进，不假设能任意切换或重选。对话取舍只使用已核实的角色、道具和开放分支。",
        "专有中文正式译名使用 Steam 简中页；未核到官方简中译名的角色名作为游戏名保留英文。",
    ],
    modes=[dict(id='default', label="魔忌 - Magin · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
