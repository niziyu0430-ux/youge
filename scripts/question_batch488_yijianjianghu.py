"""奕剑江湖 Steam 本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'YIJIAN_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《奕剑江湖》简中本体页面",
           "https://store.steampowered.com/app/2701510/?l=schinese",
           "Windows 正式本体、八人分阶段地图、三张选角卡、多人及聊天，虚构技能牌池和点数效果。",
           "仅已公布的本体体验；不确认当前匹配或试用版。"),
    source("FLOW", "Steam《奕剑江湖》已实装流派说明",
           "https://store.steampowered.com/app/2701510/?l=schinese#game_area_description",
           "官方注明新加入天道、罡气，技能点数可触发效果，局中可改走别的搭配。",
           "流派需要实际遇到；早期可换其他题。"),
    source("HALL", "官方界面：竹林大厅",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2701510/ss_0e90b809e75fd20906ba792e6bb0ec5aad2a0687.1920x1080.jpg?t=1733219605",
           "竹林木栈、角色站姿、圆形徽记、火光、开始游戏及聊天按钮。",
           "正式 Steam Windows 实机截图；按画面可见内容。"),
    source("HERO", "官方界面：请选择你的英雄",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2701510/ss_12b7fb8ac22e35a17faba1e907048e03089cc61a.1920x1080.jpg?t=1733219605",
           "倒计时、确认键、唐刀、双斧和长枪角色卡，卡面属性、奥义、推荐徽章。",
           "正式 Steam Windows 实机截图；按画面可见内容。"),
    source("POND", "官方界面：荷塘野外阶段",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2701510/ss_2860df89c23ff8e075a64e70b6b9568918d9d8d4.1920x1080.jpg?t=1733219605",
           "荷叶、水边发光圆纹，顶部野外阶段倒计时，玩家表和技能卡。",
           "正式 Steam Windows 实机截图；按画面可见内容。"),
    source("FROST", "官方界面：霜地的技能提示",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2701510/ss_72ead31c29175b313c37eac5efe24397ce25442c.1920x1080.jpg?t=1733219605",
           "冰霜地面、短暂提示技能已满级无法学习、技能与角色栏。",
           "正式 Steam Windows 实机截图；按画面可见内容。"),
    source("VILLAGE", "官方界面：黄土村落",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2701510/ss_b8497e847e7740654e76cbe6aa6160a60f464d95.1920x1080.jpg?t=1733219605",
           "黄土、木篱与屋顶、画面下方的游戏技能卡。",
           "正式 Steam Windows 实机截图；按画面可见内容。"),
    source("BLUE", "官方界面：电蓝光圈",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2701510/ss_c6e168def5d5da59e76f107147a5429da7a4db96.1920x1080.jpg?t=1733219605",
           "蓝色圆形特效与红叶树，头顶倒计时、底部牌图。",
           "正式 Steam Windows 实机截图；按画面可见内容。"),
    source("MOSS", "官方界面：青苔石院",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2701510/ss_3d598ed0b8234b309a8a4891740b4c0767b0fc1b.1920x1080.jpg?t=1733219605",
           "青苔石院、蓝色光效、可见小地图和虚构面板。",
           "正式 Steam Windows 实机截图；按画面可见内容。"),
    source("COURT", "官方界面：对决阶段",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2701510/ss_0c0d1542152fbf2fc9330f490f0be17df6cb2a2a.1920x1080.jpg?t=1733219605",
           "方格院台、顶部对决阶段字样、左侧八人名单与右侧技能图。",
           "正式 Steam Windows 实机截图；按画面可见内容。"),
]


GROUPS = [
    ("大厅起步", "从大厅氛围、人物和即时交流选择开始方式", [
        ("竹林初见", "头回进竹林大厅，你先看哪儿？",
         [("看人物和背后的圆徽", "a"), ("认一下开始游戏在哪", "navigation_information_review")], "HALL"),
        ("火边站一会", "大厅火盆在一边亮着，你会？",
         [("留一会儿看看场景", "h"), ("直接点开始游戏", "pace_flexible")], "HALL"),
        ("等朋友时打开哪里", "在大厅等朋友，你先做什么？",
         [("点开右下角聊天", "o"), ("看看中央人物的造型", "a")], "HALL"),
    ]),
    ("选角卡的信息", "同一组选角屏里作不同真实取舍", [
        ("唐刀与长枪", "唐刀和长枪都想选，你靠什么定？",
         [("挑卡面更喜欢的", "a"), ("先读奥义再确认", "b")], "HERO"),
        ("双斧的推荐", "双斧卡上有两枚推荐徽章，你会？",
         [("顺着徽章想一种搭配", "b"), ("先选角色，进局再试", "i")], "HERO"),
        ("时间快到了", "三张卡还没看完，只剩几秒了。",
         [("选一张熟悉的卡", "t"), ("把眼前这张奥义读完", "navigation_information_review")], "HERO"),
    ]),
    ("野外看图", "在场景纹理与可见路线中决定先注意哪里", [
        ("荷叶转弯", "野外走到荷塘边，你先看哪儿？",
         [("看看水边发光的圆纹", "w"), ("打开视线去找小地图", "navigation_information_review")], "POND"),
        ("村里拐角", "黄土村里看见木篱和房顶，你会？",
         [("顺着房边走进去看看", "w"), ("先认自己在地图哪边", "navigation_information_review")], "VILLAGE"),
        ("青苔石院", "到青苔石院，你把注意力放哪？",
         [("看看石地和院墙", "w"), ("看头顶还剩多少时间", "pace_flexible")], "MOSS"),
    ]),
    ("牌组变动", "在共享牌和已有组合之间选择", [
        ("新技能卡", "见到一张没用过的技能牌，你会？",
         [("这局就拿来试试", "i"), ("接着攒熟悉的那一路", "b")], "PC"),
        ("效果临门", "一条效果差一点能凑齐，又来张新牌。",
         [("先凑出那条效果", "y"), ("把位置留给新牌", "i")], "FLOW"),
        ("熟牌成排", "底下已攒了几张牌，你有空细看。",
         [("把几张牌的效果串起来", "b"), ("看看哪张卡面最有意思", "a")], "VILLAGE"),
    ]),
    ("技能与提示", "珍惜这一局的注意力，查当前提示或接着尝试", [
        ("满级提示", "冰地上弹出技能满级，你接下来？",
         [("看看牌栏还有哪张能加", "b"), ("先在冰地走走", "w")], "FROST"),
        ("天道初遇", "你这局见到天道牌，原来的牌也能续。",
         [("想看看天道怎么搭", "i"), ("先把原来那组凑完", "y")], "FLOW"),
        ("罡气接手续牌", "你分到罡气牌，却更熟另一套。",
         [("就拿罡气当这局新起点", "i"), ("沿用玩顺手的那套", "t")], "FLOW"),
    ]),
    ("阶段切换", "当新信息冒出，选择把精力用在哪", [
        ("野外的秒数", "荷塘上方的野外倒计时快走完了。",
         [("再看看手上最后一张牌", "b"), ("留意阶段什么时候变", "navigation_information_review")], "POND"),
        ("对决字样", "顶部刚换成对决阶段，你先看？",
         [("看左右的名单和技能栏", "management_status_review"), ("看场地怎么变成了方格", "a")], "COURT"),
        ("蓝光过后", "蓝圈和电光散了，你先瞄哪儿？",
         [("看看底下哪张图标亮了", "feedback_engine"), ("看看红叶树旁还有什么", "w")], "BLUE"),
    ]),
    ("同局玩家", "在看人、说话和自己探索之间选择", [
        ("名单刚刷新", "野外阶段，左侧八人名单排出来了。",
         [("看看其他人选的头像", "o"), ("先翻熟自己的牌", "b")], "POND"),
        ("聊天招呼", "你读到大厅里有人打招呼，会？",
         [("回一句，接着聊", "o"), ("先看完眼前的大厅", "h")], "HALL"),
        ("对决左栏", "方格场上，左边名单还有几个熟面孔。",
         [("记住有意思的角色名字", "c"), ("看右边他们展示的技能", "y")], "COURT"),
    ]),
    ("画面与界面", "在画面与状态提示间分配短暂注意", [
        ("电蓝一闪", "红叶旁突然亮起一圈蓝光，你眼睛跟哪？",
         [("跟着蓝圈看完整", "a"), ("认面板上发生了什么", "feedback_engine")], "BLUE"),
        ("木屋附近", "经过黄土村口时，你记哪样好找路？",
         [("记木篱和屋檐的样子", "w"), ("记小地图上的方位", "navigation_information_review")], "VILLAGE"),
        ("进冰地一刻", "第一次到冰地，你先留意什么？",
         [("地面和技能光效的配色", "a"), ("自己牌栏有没有变化", "management_status_review")], "FROST"),
    ]),
    ("回想场景", "回忆最能认出这局的视觉与人物线索", [
        ("记荷塘", "回想荷塘边那一段，你先想起什么？",
         [("水上的荷叶", "w"), ("地上亮起来的圆纹", "a")], "POND"),
        ("记大厅", "隔段时间想起竹林大厅，你记得哪样？",
         [("中央的人物站姿", "r"), ("树和火盆的颜色", "h")], "HALL"),
        ("记对决场", "想起对决阶段的方格院台，你记住了？",
         [("院台和周围的光效", "a"), ("左右栏都显示了什么", "navigation_information_review")], "COURT"),
    ]),
    ("回想选人", "分别回顾常见选角卡上推动决定的线索", [
        ("第一手唐刀", "回想你用唐刀开局那次，什么吸引你？",
         [("卡上讲的奥义", "b"), ("一眼就喜欢的卡面", "a")], "HERO"),
        ("双斧打动人", "碰到过双斧之后，你还记得哪样？",
         [("它两枚推荐徽章", "y"), ("它那张角色剪影", "r")], "HERO"),
        ("三张选一个", "回想三张卡选一张时，你更享受？",
         [("对照属性再按确认", "p"), ("先凭眼缘定人", "r")], "HERO"),
    ]),
    ("回想牌的变化", "从已试过的系统提取留在记忆里的变化", [
        ("熟配合的来路", "你记得成过的一组技能，最有意思的是？",
         [("碰巧摸到搭得上的牌", "i"), ("一步步把点数凑够", "growth_keeper")], "FLOW"),
        ("冰地弹窗再想", "想起冰地那次满级提示，你记住的是？",
         [("练到顶的那张牌", "growth_keeper"), ("提示冒出来时的冰蓝画面", "a")], "FROST"),
        ("推荐的落点", "回想选角卡的推荐，你更记得？",
         [("自己真凑过的一组", "b"), ("自己绕开推荐试过的那组", "i")], "HERO"),
    ]),
    ("回想留下什么", "回忆自己想把哪种真实经验带到下一局", [
        ("八人姓名", "回想八人同局，你愿意跟朋友讲哪段？",
         [("某个玩家给你留下的印象", "o"), ("这一局手牌怎么攒起来的", "b")], "PC"),
        ("熟路还是新路", "回想你在黄土村停过脚那次，有意思的是？",
         [("记住了一个下次还认得出的路口", "w"), ("又看到一张想试的牌", "i")], "VILLAGE"),
        ("两段交替", "回想野外转到对决时，你喜欢哪一段？",
         [("野外还能四处看看", "w"), ("一到对决画面就收紧了", "f")], "PC"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'YIJIANS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'YIJIAN_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只记录这局的注意和选择，不判断武侠技能强弱，也不推断现实性格。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="yijianjianghusteam", title="奕剑江湖", game_ids=["steam-2701510"],
    scope="Steam Windows 已正式发行本体的组局与虚构武侠界面",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "2024-08-06 公开发行。简中正式标题用奕，试用版与部分官方材料写弈剑江湖，正式条目保留奕剑江湖。",
        "按玩家过去进过的局作答。无离线模式或现时匹配可用性承诺。",
    ],
    modes=[dict(id='default', label="奕剑江湖 · undefined", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
