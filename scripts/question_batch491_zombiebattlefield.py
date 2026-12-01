"""僵尸战场幸存者 Steam 本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ZBSURV_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《僵尸战场幸存者》本体简中页",
           "https://store.steampowered.com/app/2550930/_/?curator_clanid=35263058&l=schinese",
           "ZHANG FAN 发售的单人原生 PC 本体。设定在大灾变二十年后，含俯视地图、虚拟信用点、多可选角色、各有技能属性且局内能持续提升。",
           "同名 Steam 本体，2024-08-07 商店日期；英文页和 AppDetails 交叉比对。"),
    source("ENG", "Steam Zombie Battlefield Survivors 正式本体",
           "https://store.steampowered.com/app/2550930/Zombie_Battlefield_Survivors/",
           "多种场景及各场景独有的精英，信用点可解锁人物或虚拟装备，相应属性槽允许继续提升。",
           "只记录游戏机制；不用现实武器或环境应急知识。"),
    source("GRASS", "官方画面：夜草与蓝色弧光",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2550930/ss_9180ee430070b8651ac2e7ab64ca8c2962393c27.1920x1080.jpg?t=1770428368",
           "深色草地俯视、蓝紫色弧光、左下计时、右下人物图标和圆形数值。",
           "本体实机静帧，只采用不含伤害细节的美术或可见界面。"),
    source("FIRST", "官方画面：草地局开始半分钟",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2550930/ss_8522fd8a82e2713863509c1615d2a0b8e8dabde2.1920x1080.jpg?t=1770428368",
           "早期草地局画面清楚显示左下 0:32、右下人物状态、亮色光点和草纹。",
           "本体实机静帧，只采用不含伤害细节的美术或可见界面。"),
    source("DESERT", "官方画面：浅沙和斜影",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2550930/ss_63301defa3a17e4e705065a6ff23a8c9b9c73bc7.1920x1080.jpg?t=1770428368",
           "浅色沙地、拉长斜影、俯视视角、计时窗。",
           "本体实机静帧，只采用不含伤害细节的美术或可见界面。"),
    source("SANDTIME", "官方画面：浅沙局的早期界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2550930/ss_7a13c2ddbc2a38f682cd9530f5e2137084990129.1920x1080.jpg?t=1770428368",
           "左下 0:35 与旁边数字槽，浅色地面、右下人物头像。",
           "本体实机静帧，只采用不含伤害细节的美术或可见界面。"),
    source("OPEN", "官方画面：开阔沙地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2550930/ss_cbbd243da58201784ddb9bb6ca01281668b3ad3c.1920x1080.jpg?t=1770428368",
           "明暗轮廓，开阔沙地，视角让画面边缘可见，左右底角面板。",
           "本体实机静帧，只采用不含伤害细节的美术或可见界面。"),
    source("DUST", "官方画面：沙雾渐浓",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2550930/ss_ad1a935033deef4d83ff34bd8708d16873196fec.1920x1080.jpg?t=1770428368",
           "远处沙尘颜色较深，左下计时，右侧圆形角色信息。",
           "本体实机静帧，只采用不含伤害细节的美术或可见界面。"),
    source("NIGHT", "官方画面：深色草地后段",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2550930/ss_f351ebf0c05cdbe95b50eea4b32dd8b25c58d1bc.1920x1080.jpg?t=1770428368",
           "3:20 计时、俯视夜草、少量蓝光和黄色光点、图标未变的位置。",
           "本体实机静帧，只采用不含伤害细节的美术或可见界面。"),
]


GROUPS = [
    ("本体开局", "在故事、角色和画面之间分配最初注意力", [
        ("二十年设定", "得知废土已经过去二十年，你最想干什么？",
         [("接着琢磨教会为何设下试炼", "s"), ("直接开一轮体会一下", "i")], "PC"),
        ("第一个角色", "刚能选角色时，你靠什么选？",
         [("选形象最对眼的", "r"), ("挑一项自己想练的属性", "g")], "PC"),
        ("开局看场", "草地局的画面一亮，你眼睛先放哪儿？",
         [("看看颜色和草地轮廓", "a"), ("认一下计时和人物图标", "navigation_information_review")], "FIRST"),
    ]),
    ("信用点目标", "将虚拟解锁点数归到已定目标、新面孔或下次组合", [
        ("一笔点数", "信用点刚攒够了，你想解锁什么？",
         [("我想试一位没玩过的人", "r"), ("我想添一件能另搭属性的虚拟装备", "b")], "ENG"),
        ("没到下个门槛", "信用点离想要的人还差一点。",
         [("带熟悉的人再开一轮攒它", "q"), ("换个人玩，先体验他的属性", "i")], "PC"),
        ("列表里有两位", "两个新角色都能解锁，点数只够一位。",
         [("挑有新技能的那位", "i"), ("挑最想长期养的那位", "g")], "PC"),
    ]),
    ("局内读数", "在临场状态及自己设定的小目标间做短选择", [
        ("草地前半分钟", "左下计时刚过半分钟，你更想看什么？",
         [("盯一下能不能破上次时间", "k"), ("看看右下角色状态", "management_status_review")], "FIRST"),
        ("浅沙数字", "沙地局刚开始，底下几组数字都在动。",
         [("我先弄明白各自记的是什么", "p"), ("接着玩，注意有人物变化再看", "pace_flexible")], "SANDTIME"),
        ("深夜计时", "深色草地那轮过了三分钟，你的下一步？",
         [("挑自己还想撑到的时间", "k"), ("留意这时亮起来的场景", "a")], "NIGHT"),
    ]),
    ("属性怎么长", "使用本作开放的属性成长，区分长线培养与尝试", [
        ("无上限属性", "眼前那项属性还能加，你会？",
         [("接着堆成自己的招牌", "b"), ("换一项看看会怎样", "i")], "ENG"),
        ("新角第一项", "刚换了角色，第一次见到属性选择。",
         [("沿用你熟悉的练法", "t"), ("顺着新角色的特长试一次", "b")], "PC"),
        ("成长回看一眼", "同一局连升了几次，你接着做什么？",
         [("对一下角色状态变了哪些", "management_status_review"), ("先继续，凭手感看看区别", "feedback_engine")], "ENG"),
    ]),
    ("选地图的理由", "从截然不同的图景与虚构局面中选地图", [
        ("草与沙", "玩过夜草和浅沙后，下局想去哪个？",
         [("回到有蓝色亮光的夜草", "a"), ("去开阔的浅沙认认那张图", "w")], "GRASS DESERT"),
        ("远处沙雾", "开阔沙地到远处有一层雾，你先看？",
         [("扫一眼画面边缘有什么", "w"), ("看看能否看清左下的读数", "navigation_information_review")], "DUST"),
        ("不同图的特有身影", "知道不同图有专属精英，你下一局怎么选？",
         [("去还没见过的图看造型", "c"), ("留在熟图看能撑多久", "k")], "ENG"),
    ]),
    ("哪条游戏反馈", "在画面、人物状态和破纪录间分配有限注意", [
        ("草地闪光", "草地上突然划过一条蓝光。",
         [("看它在夜色里是什么样", "a"), ("看这一下前后状态有没变", "feedback_engine")], "GRASS"),
        ("沙地斜影", "镜头里沙地投出长长的影子。",
         [("先认这些轮廓在什么方位", "w"), ("留意场景的色调和影子", "a")], "DESERT"),
        ("黄点露出来", "深夜草地边上出现了几个黄点。",
         [("看一眼那片地方还有什么", "w"), ("先把注意力留在右下状态", "management_status_review")], "NIGHT"),
    ]),
    ("重开方向", "在时间、解锁和已经试过的角色间确立下一轮", [
        ("不到一分钟", "草地没到一分钟就结束，你还想开一轮。",
         [("用原角色试试能到多久", "t"), ("换人看看他开局是什么感觉", "i")], "FIRST PC"),
        ("换一个画面", "连开几轮都是浅沙，你还想再玩。",
         [("换深色草地看另一个画面", "w"), ("留在熟场把时间往前推一点", "k")], "DESERT GRASS"),
        ("用惯的人与新人物", "解锁了新人，但常用的人已玩顺。",
         [("现在就拿新人试一轮", "i"), ("再玩一轮熟的边攒点数", "q")], "PC"),
    ]),
    ("眼前一片废土", "比较同一时刻可能出现的界面或视觉意图", [
        ("沙地很空", "刚跑到没什么东西的沙地，你会？",
         [("看一眼远处画面有没有新地标", "w"), ("看看这一轮过了多长时间", "game_recording")], "OPEN"),
        ("夜色和头像", "夜草里看不清远处，右下头像一直在。",
         [("认角色状态，免得看漏数字", "management_status_review"), ("先看清草色和光圈", "a")], "GRASS"),
        ("黄点和差一点", "沙地出现几个亮点，计时也快到整数。",
         [("注意附近是哪里亮了", "w"), ("看计时能不能跳到下个整分", "k")], "SANDTIME"),
    ]),
    ("回想切换过的场景", "回想夜草、沙地与独有造型", [
        ("夜草记忆", "想起那张深色草地图，你首先想到？",
         [("草地上划过的蓝紫色光", "a"), ("计时在那一局多走了一截", "k")], "GRASS NIGHT"),
        ("沙地远处", "想起浅沙那几局，最鲜明的是？",
         [("雾里一层层的景深", "a"), ("刚进去就能看清的开阔感", "w")], "DESERT OPEN"),
        ("两张图的不同", "回想两种场景换着玩，什么最有意思？",
         [("每张图的颜色很不一样", "a"), ("见到图里独有的虚构精英", "c")], "ENG GRASS DESERT"),
    ]),
    ("回想解锁", "回忆给长期目标的动力", [
        ("第一笔攒成", "第一次用信用点解锁时，开心在哪？",
         [("看着点数终于攒到够用", "g"), ("能试到一位从没玩过的人", "i")], "PC"),
        ("常用头像", "你记得草地局右下那个常用头像，更喜欢？",
         [("那个人的形象一眼好认", "r"), ("已经熟悉他能养的属性", "b")], "FIRST PC"),
        ("点数给对了", "一次信用点没有白花，你怎么知道？",
         [("新解锁的人很合我手", "feedback_engine"), ("我解锁项目又多了一项", "c")], "PC"),
    ]),
    ("回想角色长起来", "区分培养、试验与熟练", [
        ("多次升级", "回想连续升级的一局，你最满意哪一段？",
         [("一项能力确实累起来了", "g"), ("试了几项才找到合适的组合", "b")], "ENG"),
        ("对比不同角色", "想起你换了角色的那一局，记住哪样？",
         [("他的初始属性和旧角色的差别", "b"), ("重新学一遍节奏的过程", "t")], "PC"),
        ("能力看明白", "回想熟悉角色的属性，最有意思的是？",
         [("看懂状态栏怎么变", "feedback_engine"), ("试出自己愿意一直养的属性", "g")], "ENG GRASS"),
    ]),
    ("回想一局记忆", "同一作品里留下的是判读、计时或环境", [
        ("半分钟画面", "想起草地局开头半分钟，你先浮现哪样？",
         [("不知不觉就开始盯左下时间", "k"), ("夜草上有什么闪闪发亮", "a")], "FIRST"),
        ("沙雾后段", "回忆沙尘比较浓的那一轮，你最有感觉的是？",
         [("画面层次一变就知道走了一阵", "a"), ("底下那个时间挂在眼角", "game_recording")], "DUST"),
        ("个人目标", "回想自己最愿重开的一局，你还想争取什么？",
         [("让计时比那局更长", "k"), ("换一套成长组合看看", "i")], "ENG"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ZBSURVS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ZBSURV_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只描述本作里的游玩偏好。题不要求真实操作经验，也不从游戏表现推断现实能力。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="zombiebattlefieldsurvivorssteam", title="僵尸战场幸存者", game_ids=["steam-2550930"],
    scope="2024-08-07 公开发行的原生 Windows 单人本体；以俯视场景、信用点、角色升级与局内可见界面为限",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 正式简中名《僵尸战场幸存者》；英文 Zombie Battlefield Survivors。与其他同题材幸存者游戏、独立试玩分开。",
        "地点采用画面描述而非未核实的关卡名；信用点是本作虚拟解锁资源。",
    ],
    modes=[dict(id='default', label="僵尸战场幸存者 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
