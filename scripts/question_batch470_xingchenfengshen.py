"""Xingchen Fengshen, the independently installable Steam Windows derivative.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'XINGCHENFENGSHEN_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("CN", "开发者在 Steam 的独立 Windows 正式商品页",
           "https://store.steampowered.com/app/2214430/_/?l=schinese",
           "显示 PC 与网页、安卓并存，简中名称、城池、种田、仙山扫荡、斩三尸和需游戏账户的信息。",
           "官方 Windows 正式发行，当前连接未经测试"),
    source("HOME", "星辰封神开发者官方网站",
           "https://xcbfswd.cn/",
           "基础路线的仙人、装备、坐骑、法宝、官职、仙山与新手入口。",
           "以游戏历史体验为题，不推断区服状态"),
    source("EARLY", "开发者新手图文说明 0–11 级仙山普通路线",
           "https://xcbfswd.cn/xinshou/",
           "说明独立客户端、创建君主、角色命名、城池、仙山。基础路线有秋伊苒、若水愁、经验蟠桃、飞升封神、扫荡与封神塔。",
           "只采用游戏中正式面板及早期成长，不采纳旧版外部工具"),
    source("HERO", "星辰封神官方基础路线人物信息",
           "https://www.xcbfswd.cn/shenxian/",
           "秋伊苒、若水愁、凌雪琼、蓝月歆和星辰阶段的秦羽、黑羽及侯费。",
           "角色名与收集感受"),
    source("MOUNT", "星辰封神官方君主路线和法宝说明",
           "https://www.xcbfswd.cn/zhugong/",
           "斩尸后更换君主形象，新增道果、不同职业的法宝装备权限；此题不要求任何特定后期条件可达。",
           "采用 Steam 已实装并得到游戏官网确认的玩法"),
    source("MTNS", "星辰封神官方仙山内容表",
           "https://www.xcbfswd.cn/44303/",
           "紫玄大阵、岩巫妖洞、损仙洞府、迷神大殿和幻境山分列、各有等级。",
           "只作游戏目的地，无掉率或效率指导"),
    source("SETS", "星辰封神官方装备展示",
           "https://www.xcbfswd.cn/zhuangbei/",
           "普通轮回套、毁灭套、时间套、能量套和幻境对应套装的游戏装备。",
           "只问游戏物品"),
    source("TITLE", "开发者 1.48 官职与进度档案",
           "https://www.xcbfswd.cn/gonglue/",
           "人界和六道官职与奖励列表、任务早期赠礼、若水愁与封神塔。也记录其为旧页游衍生版本。",
           "只取虚构进度奖励与版本史"),
    source("CITY", "Steam 原版 城池田地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2214430/ss_18b567257bcc619e84f220da2fd9d99c48ae41f6.1920x1080.jpg?t=1670324951",
           "城池河边、放置的建筑和一整片田格组成家园面板。",
           "独立 Windows 客户端原版 Steam 实装画面"),
    source("GEAR", "Steam 原版 装备锻造页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2214430/ss_f661904d29bba395852f2bdeda551fafb06d6870.1920x1080.jpg?t=1670324951",
           "黄色装备预览、粉色仙石、材料格、逐级开插槽。",
           "独立 Windows 客户端原版 Steam 实装画面"),
    source("LOGIN", "Steam 原版 Windows 登录窗口",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2214430/ss_bdab5ddb3287aabc5b037e23cda7374f3bdd9238.1920x1080.jpg?t=1670324951",
           "有冷暖色主角立绘、旧式图标和 Windows 窗口标题。",
           "独立 Windows 客户端原版 Steam 实装画面"),
    source("RESEARCH", "Steam 原版 修仙院面板",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2214430/ss_0c7398f81df847a18433bbe63c750c99ff1f45f3.1920x1080.jpg?t=1670324951",
           "左侧为可查看的研究项目，详细提示显示建筑等级、各类资源条件和建造时间。",
           "独立 Windows 客户端原版 Steam 实装画面"),
    source("LOCALMAP", "Steam 原版 地图近景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2214430/ss_d05d6eb2539bcf1382e2ecffd198e73a85ee50ce.1920x1080.jpg?t=1670324951",
           "可见湖泊、仙山、地形和眼前的城，地图上点位可显示信息。",
           "独立 Windows 客户端原版 Steam 实装画面"),
    source("WORLD", "Steam 原版 世界图及筛选",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2214430/ss_c73ecf3d902d46baa0c20724579610c6b926fcc4.1920x1080.jpg?t=1670324951",
           "昆仑、巫族与其他地图名称，角落可选择显示本城、名城、野地、仙山等。",
           "独立 Windows 客户端原版 Steam 实装画面"),
    source("SKY", "Steam 原版 仙人画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2214430/ss_bc979d8c858ca2cf64c2b0f3e04364791a7259d0.1920x1080.jpg?t=1670324951",
           "迷雾、洞窟和发光浮台，对话与数值出现在画面边缘。",
           "独立 Windows 客户端原版 Steam 实装画面"),
]


GROUPS = [
    ("城里先做什么", "分配首次启动时的建设注意力", [
        ("城田两件事", "有了第一座城，田地和建筑都能动。你先去哪？",
         [("先点开田地，想把门前那片地安排好", "h"), ("打开城里的建筑，想看看可以升哪些", "y")], "CITY"),
        ("修仙院材料", "修仙院里两项都想试，可资源只够一项。你怎么挑？",
         [("先读需求栏，看看哪项材料更齐", "management_status_review"), ("选我还没见过的项目，先看看会出现什么", "i")], "RESEARCH"),
        ("河边布局", "回城时看见一片空地。你今天想先做哪件？",
         [("摆些新建筑，城里轮廓更完整", "b"), ("先把已有建筑升一下，多看见一点进度", "g")], "EARLY"),
    ]),
    ("选本城还是远处", "使用地图去认识一个地方", [
        ("世界图筛选", "打开大地图时标记太多，你先想看哪类？",
         [("先只看本城和附近点位，认清自己在哪", "navigation_information_review"), ("先看仙山标记，挑个没见过的地方", "w")], "WORLD"),
        ("看枕边小图", "在区域图看到两个仙山标记，你想先点开哪个？",
         [("先点城旁近的，看看地点写着什么", "navigation_information_review"), ("点地图另一头，好奇那里是什么地貌", "w")], "LOCALMAP"),
        ("零级山后", "紫玄大阵已经熟了，接下来想去哪？",
         [("继续待在紫玄大阵，把这一段玩熟", "t"), ("去看岩巫妖洞，想知道新山是什么样", "w")], "MTNS"),
    ]),
    ("一个选择交给谁", "在游戏人物间分配关注和成长道具", [
        ("小秋刚获得", "领到秋伊苒以后，你先做什么？",
         [("翻开人物页看看她的法宝和立绘", "r"), ("把经验蟠桃备好，想让她从低级慢慢长起来", "g")], "EARLY"),
        ("若水愁备齐了", "若水愁已经到手，手上还只有一份经验。你给谁？",
         [("留给刚来的若水愁，看看她往后怎么长", "g"), ("给一直用着的那位，让她先走完当前进度", "r")], "EARLY"),
        ("蓝月歆的法宝", "看上蓝月歆的法宝，你打算把今晚花在哪？",
         [("看看封神塔里的法宝兑换还差多少", "management_status_review"), ("先去继续当前仙山，法宝留到下次", "q")], "EARLY"),
    ]),
    ("过一层还是先停", "选择下一轮游戏的节奏", [
        ("旧山能扫荡", "一座打过的仙山已经能扫荡。你怎么安排这次？",
         [("开扫荡，留点时间回城整理", "pace_flexible"), ("去开下一层，想看没见过的东西", "w")], "CN"),
        ("刚进封神塔", "打开封神塔还有楼层没打完，你现在做什么？",
         [("留在塔里，看看能不能比上次更进一步", "k"), ("先去做手头的主公任务，塔放到之后", "q")], "EARLY"),
        ("熟悉和陌生两座山", "正常仙山和七级幻境山都能去，你今天挑哪边？",
         [("还去现在熟悉的地方，把现阶段进度走稳", "t"), ("试一次幻境山，想看看那边的场景", "w")], "MTNS"),
    ]),
    ("东西拿到手以后", "整理游戏装备或规划一套收集", [
        ("首个锻造界面", "第一次翻到装备锻造，你先去看什么？",
         [("看预览，弄清这件装备的插槽", "navigation_information_review"), ("打开自己的背包，看看哪些材料已经有了", "management_status_review")], "GEAR"),
        ("两种套装", "拿到一件幻境套部件，但普通套快齐了。你会怎么选？",
         [("继续补齐已有那一套，给自己一个念想", "c"), ("留好新部件，往后试试幻境一套", "b")], "SETS"),
        ("新装备先看哪", "背包多了件新装备，你怎么看它值不值得用？",
         [("看主公现在戴什么，比较两件的属性", "f"), ("先记住是在哪座山拿的，之后想再找同套", "c")], "SETS"),
    ]),
    ("仙人面板上的下一步", "取舍飞升、换伙伴或手里的成长道具", [
        ("可以飞升的节点", "一位神仙终于可以飞升。你想怎么做？",
         [("现在飞升，这个角色到了新阶段", "g"), ("先沿着现在的进度玩一阵，再让她飞升", "pace_flexible")], "EARLY"),
        ("只够一位涨经验", "有经验蟠桃，队伍里一老一新。你先用在哪？",
         [("给新人，想早一点看看她养起来的样子", "g"), ("留给老伙伴，离下一个境界就差一点", "r")], "EARLY"),
        ("主公道果和换装", "主公斩尸完，能看道果和专属装备。你先去哪？",
         [("先打开角色页，看新的形象和装备", "a"), ("先看大罗道果，想知道下一阶段怎么长", "g")], "MOUNT"),
    ]),
    ("留一段时间给进度", "从普通推进、关卡结果和官职中选择", [
        ("任务页面余一项", "任务还有一项就能领早期奖励，你会怎么选？",
         [("把它做完，今天领到这份新手奖励", "q"), ("先回城调整一下，奖励晚点也行", "pace_flexible")], "EARLY"),
        ("刚拿到上场奖励", "仙山结算后真多了些东西，你现在想干什么？",
         [("看包里，想知道这次带回来哪些装备", "c"), ("接着进下一层，想看看结果能走到哪", "k")], "CN"),
        ("换官职前", "官职已经快够下一级了，你会先忙哪件？",
         [("看这一级还差什么，把进度补上", "k"), ("先继续收装备，等自然到了再升", "g")], "TITLE"),
    ]),
    ("留在眼前还是再探一点", "在有地名的新路和画面之间安排", [
        ("城外多看看", "城外图里山和水都能点看，你会停在哪里？",
         [("留在城边慢慢认周围这一圈", "h"), ("把画面往新区域移，多看看地图各处", "w")], "LOCALMAP"),
        ("法宝还没见过", "刚看到新法宝名字，你会先做什么？",
         [("先打开法宝页，看看外观和归谁用", "c"), ("先忙今天的仙山，等拿到时实际试", "q")], "MOUNT"),
        ("城里还剩一点时间", "退游戏前城里还能点一次，你先去哪？",
         [("回修仙院看研究排到哪了", "management_status_review"), ("看看一排农田，想把这段玩得松一点", "h")], "CITY"),
    ]),
    ("哪些地方留下印象", "回顾旧式地图、角色美术与城池", [
        ("城池地块", "回想河边那片城池，你更容易记起什么？",
         [("一排排田地挨着老式的城楼", "a"), ("最初空着的地，后来出现了我的建筑", "b")], "CITY"),
        ("洞窟浮台", "仙人踩着发光浮台那幕，你记住哪部分？",
         [("暗色洞窟里，浮台的颜色特别亮", "a"), ("自己养起来的角色出现在新地方", "r")], "SKY"),
        ("地图大区", "摊开那张世界图，你最喜欢找什么？",
         [("昆仑和各地标记落在什么地方", "w"), ("已经常走的那几处，能一眼认出来", "h")], "WORLD"),
    ]),
    ("哪种成长记得住", "回顾人物和自己熟悉的进度", [
        ("飞升之后", "回想第一次让神仙飞升，哪方面更让你高兴？",
         [("跟了我一阵的人到了下一个境界", "r"), ("游戏面板的进度重新开始，又有继续养的目标", "g")], "EARLY"),
        ("小秋或若水愁", "想起最早养的那几位，你更珍惜哪件事？",
         [("小秋一路跟着我过了不少小阶段", "r"), ("后来遇到若水愁，才有了更想换着养的人", "w")], "EARLY"),
        ("官职显示", "哪次官职升上去让你最愿意记住？",
         [("刚做完一串条件，界面终于给了明确的结果", "f"), ("它刚好是我一直定给自己的下一关目标", "k")], "TITLE"),
    ]),
    ("哪些收集值得花时间", "回顾最能记住的物件及地图", [
        ("套装到齐", "终于见到自己想收的一套，你最满意哪点？",
         [("同一套的名字和造型对上了", "a"), ("一个个部件慢慢填了起来", "c")], "SETS"),
        ("记住一座仙山", "回想第一次逛紫玄大阵和岩巫妖洞，你更记得哪面？",
         [("地图从一个地名接到另一个，想去更多地方", "w"), ("认识了这两个名字和各自能拿到的东西", "c")], "MTNS"),
        ("主公形象改了", "看到斩尸之后新形象，为什么会想多看一眼？",
         [("想认清换了什么服装和效果", "a"), ("这一眼能看出自己把主公养到了哪", "g")], "MOUNT"),
    ]),
    ("如果留一个画面", "回顾最愿再开的普通游戏体验", [
        ("登录时的画", "看回旧式登录图，你认得的是什么？",
         [("一眼能看出的蓝红配色和修仙人物", "a"), ("每次从登录进来，知道接着就能去熟悉的城", "h")], "LOGIN"),
        ("看下一个境界", "如果只回去玩一小段，你最舍不得哪块？",
         [("沿着基础路线再看几座没去过的仙山", "w"), ("打开自己的神仙页，看这几个人走到了哪一步", "r")], "HOME"),
        ("旧山想再来", "隔一阵重新回熟悉的仙山，你想找回什么？",
         [("这座山的进度一次比一次过得顺的感觉", "t"), ("找一件以前漏掉的套装部件", "c")], "MTNS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'XINGCHENFENGSHENS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'XINGCHENFENGSHEN_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="本作是已发行的衍生修仙网游，另有网页和安卓端；题目体现 Steam 客户端玩家已经体验的内容，避免与相似旧页游混用。不假定区服在线、赞助路线可用或游戏可离线。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="xingchenfengshensteam", title="星辰封神", game_ids=["steam-2214430"],
    scope="Steam 2214430 独立 Windows 客户端的基础星辰变路线、城池、仙山和角色成长。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "题面只写游戏内城市、仙人、面板和虚构成长。版本按发行时及开发商已实装内容核对。较后期的体验保留普通本体替代。",
    ],
    modes=[dict(id='default', label="星辰封神 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
