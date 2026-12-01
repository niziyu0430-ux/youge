"""飛天歷險2025 Steam 港澳运营版历史体验专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DOMOHK_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《飛天歷險2025》港澳发行版产品页",
           "https://store.steampowered.com/app/2899890/?l=tchinese",
           "SOFTSTAR、Hong Kong GameStar，原生 Windows，Steam App 2899890，2024-06-18，昆仑镜世界，御剑、转职、生活采集、朋友、卡通表情与泡泡对话。",
           "仅此发行版历史；Steam 没有把单人活动列为离线模式。"),
    source("END", "Hong Kong GameStar 同 App 正式结束营运公告",
           "https://steamcommunity.com/app/2899890/announcements/",
           "该 App 公告《飛天歷險2026》2026-11-25 09:00 结束营运，所有该运营版服务器关闭；同一社区标题 2024。",
           "所有选择以过去实际经历为前提，不涵盖其他运营方的版本。"),
    source("GUIDE", "Hong Kong GameStar 港澳运营版官网：新手、友好互动和采集炼化",
           "https://domo.hkgamestar.com/ganmeTone.html?tab=0",
           "镜王和长阳城、指南中的新手种族任务、转职仙人和天赋仙人、好友即时通讯与组队、劳动者一号／长阳庙／麦吉乡、生活技能采集与炼化。",
           "官网部分转载旧攻略且提醒版本差异，题只取运营方直接新手教学中已说明的项目，并与本 App 出品资料交叉核对。"),
    source("STREET", "2025 港澳游戏玩家的回坑经历",
           "https://forum.gamer.com.tw/Co.php?bsn=07135&sn=388390",
           "玩家回顾 2025 新手任务后到长阳城，长阳指导员和镜王小秘书提供不同信息，以及城里逛 NPC 的经历。",
           "限实玩者报告的历史入口，用同版官网查长阳城新手流程，不采推荐升级路线。", "firsthand"),
    source("FLY", "官方画面：从屋脊上飞过",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2899890/ss_3fe4025ac8d26902d250cc55f3a44ee25730353c.1920x1080.jpg?t=1795835089",
           "蓝紫天色，高于屋脊的数位角色，形状不同的飞行外观、游戏蝴蝶形翅膀及粉色外观。",
           "Steam app 2899890 的历史官方实机；用于画面及界面，不推断仍可连接。"),
    source("LANTERN", "官方画面：城门灯笼和挥手",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2899890/ss_d7b9c534eb19f41ee5622b021d485b66bdc0cd25.1920x1080.jpg?t=1795835089",
           "城门前的灯笼排列，人物戴猫耳、白色羽翼且做挥手表情。",
           "Steam app 2899890 的历史官方实机；用于画面及界面，不推断仍可连接。"),
    source("HALL", "官方画面：挂画大厅合照场景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2899890/ss_f39a6c97c39105897ba108a23c1ff8a8ef5205a4.1920x1080.jpg?t=1795835089",
           "红柱、图案壁幔、方格地，多个卡通角色和不同衣着、翅膀饰物。",
           "Steam app 2899890 的历史官方实机；用于画面及界面，不推断仍可连接。"),
    source("ROOFS", "官方画面：雨中飞过紫色屋檐",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2899890/ss_0eeb6c08759c88062e9d3eba9da0c9c24a5a61ee.1920x1080.jpg?t=1795835089",
           "紫色色调，屋檐、灯、飞在空中的人及不同座具，竖细线雨景。",
           "Steam app 2899890 的历史官方实机；用于画面及界面，不推断仍可连接。"),
]


GROUPS = [
    ("刚进镜中", "以回忆当时的行动方式写最早个人体验", [
        ("问镜王", "当时新手任务让你回报镜王，你先做了什么？",
         [("顺着去听他接着怎么说", "s"), ("先把初到的地方多认一认", "w")], "GUIDE"),
        ("长阳两个入口", "初到长阳城，你更想先找谁？",
         [("去听长阳指导员说城里有什么", "navigation_information_review"), ("找镜王小秘书看这次有什么进度奖励", "g")], "STREET GUIDE"),
        ("镜子里的人", "当时听说自己被带进昆仑镜，你更好奇？",
         [("镜王让人来的真正原因", "s"), ("自己能扮成什么样的人", "r")], "PC GUIDE"),
    ]),
    ("长阳城怎么逛", "在当年的引导、气氛和任务中做可见选择", [
        ("先看几盏灯", "那时路过城门的一排灯笼，你会？",
         [("停一下看看夜景", "h"), ("继续去找手上任务的人", "q")], "LANTERN GUIDE"),
        ("城里谁能教", "长阳城里有多位能教你东西的 NPC。",
         [("先去把生活技能那边问清楚", "g"), ("先逛城，遇到谁就看看", "w")], "GUIDE"),
        ("新手向导", "当年听长阳指导员提到城里的 NPC，你会？",
         [("挑眼下用得上的一位先找", "q"), ("按指引认几个没见过的位置", "w")], "STREET"),
    ]),
    ("当时选职业", "从已有转职任务、资格和原有角色长线写可行取舍", [
        ("老百姓准备换职", "当时能接转职任务了，你先做？",
         [("读完职业特点再挑", "navigation_information_review"), ("挑一个最想扮演的先试", "r")], "GUIDE PC"),
        ("拿到第二个资格", "你已拿到另一份职业资格，当时怎么做？",
         [("找转职仙人换过去试试", "i"), ("先留在练熟的职业", "t")], "GUIDE"),
        ("转职仙人给的资料", "当时看转职仙人的职业介绍，你最关注？",
         [("哪些职业有想用的天赋", "b"), ("哪个职业像自己想扮的角色", "r")], "GUIDE PC"),
    ]),
    ("附挂的玩法", "比较曾见过的主副天赋界面与各职业打法兴趣", [
        ("副天赋一栏", "当年能换副天赋时，你先想搭什么？",
         [("试个和平常选法不一样的", "i"), ("把常用的组合做顺", "b")], "GUIDE PC"),
        ("天赋分几栏", "当年打开天赋页，你先翻哪块？",
         [("对照主动和被动的差别", "p"), ("找现在养的职业那一块", "g")], "GUIDE"),
        ("新资格先放一放", "当时解锁了职业还没试，你会？",
         [("先去看看它的基础天赋", "b"), ("先把手上那段剧情走完", "s")], "GUIDE PC"),
    ]),
    ("镜中生活技能", "已核实长阳的生活入门及选材趣味", [
        ("麦吉乡教什么", "那时你到长阳庙见麦吉乡，会先问什么？",
         [("哪种采集最想先试", "i"), ("怎么起步把一项练熟", "t")], "GUIDE"),
        ("选择一项采集", "当时能在镜里采集，你想先学？",
         [("先试钓鱼，想看看水边", "h"), ("先试农耕，想多存些料", "c")], "GUIDE"),
        ("材料攒了点", "当年攒了原料，你接着更想怎么用？",
         [("拿去试试游戏里的炼化", "b"), ("先去别处看看采得到什么", "w")], "GUIDE PC"),
    ]),
    ("飞到哪里", "实际古城、飞行与过去的自由行体验", [
        ("屋脊上去以后", "第一次飞到屋脊上方，你往哪看？",
         [("看看城里的路线怎么绕", "w"), ("看看天色下的屋顶", "a")], "FLY PC"),
        ("下雨那次", "曾经在紫色屋檐上飞过雨景，你会？",
         [("慢一些，看看雨和灯", "h"), ("先飞去原来想去的地方", "q")], "ROOFS PC"),
        ("还没飞的时候", "没学飞行时在长阳城走路，你先想到？",
         [("看看熟路上还有什么没留意", "w"), ("把新手事情先顺手办完", "q")], "GUIDE"),
    ]),
    ("造型和动作", "可见服装、角色动作和场合改变自己的偏好", [
        ("灯笼下挥手", "老画面里别人对你挥手，你更愿意？",
         [("也用一个表情回他", "o"), ("先看看他那对白翅膀", "a")], "LANTERN PC"),
        ("大厅各自的外观", "在红柱挂画大厅见过不同造型，你先看？",
         [("看看各人衣着怎么配", "a"), ("看看不同角色站在一起的感觉", "r")], "HALL"),
        ("聊起来的气泡", "当年看到气泡对白冒出来，你通常？",
         [("等着把话看清再看别处", "s"), ("先看人物说话时的动作", "r")], "PC"),
    ]),
    ("有朋友在线那年", "只取历史行为，保留可由单人任务体验触达的选项", [
        ("即时通讯一角", "当年打开好友窗口，朋友发来一句问候。",
         [("停下来聊几句", "o"), ("先做完自己的事再回", "pace_flexible")], "GUIDE"),
        ("好友组队邀请", "那时朋友从名单里发来组队邀请，你会？",
         [("去汇合，想边逛边聊", "o"), ("先把现在的个人剧情看完", "s")], "GUIDE PC"),
        ("第一次开聊天页", "初逛长阳时看到即时通讯，你怎么选？",
         [("看看这页有哪些好友功能", "navigation_information_review"), ("先关掉窗口去认城里的人", "w")], "GUIDE STREET"),
    ]),
    ("回想镜中世界", "回顾实玩引导、飞行与叙事设定", [
        ("是谁叫你来的", "想起入门要回报的镜王，你还记得？",
         [("第一次被招进昆仑镜的理由", "s"), ("第一次摸清新手任务怎么接", "q")], "GUIDE PC"),
        ("镜中没有同一个时代", "回顾玩过的昆仑镜，你更喜欢哪一处？",
         [("各时代的人和故事能碰在一起", "s"), ("就当这里是自己另外一个身份", "r")], "PC GUIDE"),
        ("长阳方向感", "回想第一次在长阳城兜过的路，最喜欢？",
         [("路走熟了，认得出那些人", "w"), ("起步时推进了几段引导", "q")], "GUIDE STREET"),
    ]),
    ("回想职业与生活", "能交代长期选择的真实体验", [
        ("我试过的几个职", "当年换过职业后，什么最有成就感？",
         [("常玩的那一职越来越顺手", "t"), ("切到新职业不用重建角色", "i")], "GUIDE PC"),
        ("把天赋带去别处", "你曾用过副天赋，最满意哪样？",
         [("自己摸到的组合真合手", "b"), ("能换职业但保持原来一项长处", "g")], "GUIDE PC"),
        ("城外采集", "当年第一次去长阳庙采集，你记得？",
         [("找到了一个还能再去的地方", "w"), ("背包里多了能拿去炼化的料", "c")], "GUIDE"),
    ]),
    ("回想画面", "任选外观、夜景或飞行这类确定已见的美术", [
        ("从屋脊上回头", "回想那时飞过城里的屋顶，你先想起？",
         [("房瓦在脚下一片片排开", "a"), ("终于能换个方向逛这座城", "w")], "FLY PC"),
        ("红柱厅留下什么", "记得红柱大厅那几个人物时，你先想起？",
         [("各人的扮相特别容易认", "a"), ("几个角色在同一屏的热闹", "o")], "HALL"),
        ("灯下那对翅膀", "想起灯笼下的白翅膀角色，你记得？",
         [("灯的暖色映在翅膀上", "a"), ("那个家伙挥手很有意思", "r")], "LANTERN"),
    ]),
    ("回想当年为什么留下来", "从普通历史游戏活动里选记忆起点", [
        ("熟识了一个朋友", "如果当年用过好友窗，你更怀念？",
         [("还有人上线就来和我说话", "o"), ("大家顺路逛地图的经历", "w")], "GUIDE END"),
        ("学会一项生活本领", "回想第一次把原料在游戏里炼化，你喜欢？",
         [("弄清材料能怎么变", "p"), ("终于有个自己能反复做的物品", "g")], "GUIDE"),
        ("小故事的理由", "想起当年跟过的一小段镜中剧情，你还想？",
         [("再听听那个角色后来怎样", "s"), ("经过一次当初没留心的地方", "w")], "PC GUIDE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DOMOHKS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DOMOHK_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="题只描述曾经玩过的港澳运营版。作品设定与游玩选择均不推断现实能力或性格。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="dreamofmirroronlinesteamhk", title="飛天歷險2025", game_ids=["steam-2899890"],
    scope="2024–2026 年 Steam App 2899890 的原生 Windows 港澳运营版，按当年已体验的剧情、长阳城、生活、御剑、职系和朋友界面作答",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 商店题名为《飛天歷險2025(Dream Of Mirror Online)》，社区仍显示《飛天歷險2024》，同 App 官方最新公告称《飛天歷險2026》。均对应 SOFTSTAR ENTERTAINMENT／Hong Kong GameStar 同一独立 Steam Windows 发行，2024-06-18 公开。",
        "运营方公告：该版于 2026-11-25 上午 9 时结束运营，所有该运营版游戏服务器已关闭。本包适用玩过的历史体验，不声称今天有离线或可连服务器，也不适用于其他发行区或单机正传。",
        "保留正名原繁体、简体可搜。题面使用简体，对应官网 NPC、界面转成简体；不要求现实个人信息、付费内容、到达高阶副本或实际组队。",
    ],
    modes=[dict(id='default', label="飛天歷險2025 · Steam Windows 历史体验", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
