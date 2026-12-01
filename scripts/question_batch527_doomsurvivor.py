"""末日幸存者：尸潮来袭的 Steam Windows 本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DSHR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Crazy Studio 的 Steam 简中店铺",
           "https://store.steampowered.com/app/4520940/Doom_Survivor_Horde_Rush/?l=schinese",
           "五个角色、18 个生存难度、五分钟试炼、无尽与三类界面；艾达起始、代号6B幻影、威斯克图标和各类面具/翅膀。",
           "确切 Steam 单人 Windows 商店独立本体。只讨论虚构外观和成长。"),
    source("level", "开发者公告 · 升级候选和资源优化",
           "https://steamcommunity.com/games/4520940/announcements/detail/1830163047254099",
           "官方补丁确认局内角色升级时有技能选择、可用键盘确认，以及金币和钻石供长期成长。",
           "不转录操作键、武器、概率或数值。"),
    source("crystal", "同一 Steam 本体商店 · 玩家实测",
           "https://store.steampowered.com/app/4520940/Doom_Survivor_Horde_Rush/?curator_clanid=45335586&l=schinese",
           "玩家实测采集水晶加经验，局内升级时选一项增益；结合官方截图确认蓝晶外观。",
           "只用实际玩过后观察到的界面，不用推荐评价或攻略。", "firsthand"),
    source("night", "官方图 · 枯树林暖色火光",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4520940/1573f752251536b65a278baaf16bb2214acc3914/ss_1573f752251536b65a278baaf16bb2214acc3914.1920x1080.jpg?t=1792060145",
           "蓝黑地面、暖色大光、蓝色颗粒、左上红心与 Lv、顶部时钟。",
           "只问美术与 UI。"),
    source("rays", "官方图 · 深蓝地面和红线",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4520940/0efe160e03c28466928d9169a2a66062c6b65f41/ss_0efe160e03c28466928d9169a2a66062c6b65f41.1920x1080.jpg?t=1792060145",
           "深蓝的地图、红色光线、左上红心数和右上时间。",
           "不将红线写成现实武器。"),
    source("sand", "官方图 · 沙地和紫绿光圈",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4520940/0a94de3e2dde7fbe67b4a658c37b6c5c2517c928/ss_0a94de3e2dde7fbe67b4a658c37b6c5c2517c928.1920x1080.jpg?t=1792060145",
           "浅灰褐地面、紫线和泛绿图案，角色和散落蓝晶。",
           "只描述画面可见变化。"),
    source("field", "官方图 · 荒地的素材",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4520940/8c3474774ee8f9a0960db12254fb33516b2f54ca/ss_8c3474774ee8f9a0960db12254fb33516b2f54ca.1920x1080.jpg?t=1792060145",
           "枯树、绿褐色地面、紫色环状物和蓝晶。",
           "不从一张图推掉落概率或固定地点。"),
    source("blue", "官方图 · 蓝线和多色圈",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4520940/76f4793d0d3f9a07f5fb9b763ed3b3c3f6d93f24/ss_76f4793d0d3f9a07f5fb9b763ed3b3c3f6d93f24.1920x1080.jpg?t=1792060145",
           "蓝白色光斑、多个暖色区域及叠出的 HUD 数值。",
           "只用游戏特效。"),
    source("hero", "官方图 · 英雄选择页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4520940/c8c1958d4563ff17dc69fe2c3cf2ab5c757aea87/ss_c8c1958d4563ff17dc69fe2c3cf2ab5c757aea87.1920x1080.jpg?t=1792060145",
           "五个可选角色格、底部卡片，威斯克名称、头像与属性面板、开始按钮。",
           "不猜正式角色获得顺序或具体搭配。"),
    source("talent", "官方图 · 天赋页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4520940/e3fcaa198f9288111cd4d987555fc7aaefea247a/ss_e3fcaa198f9288111cd4d987555fc7aaefea247a.1920x1080.jpg?t=1792060145",
           "多个天赋项目与等级、绿色升级按钮，显示诚心祝祷等虚构图标。",
           "仅问菜单、图标和等级。"),
]


GROUPS = [
    ("先选谁开局", "三种玩家进度都能在已实装选人页选择。", [
        ("刚用艾达", "进英雄页准备开第一轮，你会？",
         [("直接用起始艾达感受节奏", "t"), ("先把另外几位说明翻一遍", "navigation_information_review")], "store hero"),
        ("威斯克的面板", "翻到威斯克时，你先注意哪儿？",
         [("看墨镜人物的像素造型", "a"), ("先读面板，再决定要不要换", "management_status_review")], "hero"),
        ("解锁代号6B", "解锁了代号6B，你准备？",
         [("马上试新角色，看幻影效果", "i"), ("让已经熟练的角色再过一关", "t")], "store hero"),
    ]),
    ("三种菜单怎么选", "用不同模式给出清楚的时间或目标差异。", [
        ("只够五分钟", "只剩五分钟，你怎么安排？",
         [("开五分钟试炼，看看能到哪", "q"), ("等下次时间够再开一局", "pace_flexible")], "store"),
        ("难度刚往上开", "生存下一级难度亮了，你要？",
         [("立刻试新难度", "k"), ("继续跑熟这档再换", "t")], "store"),
        ("准备玩无尽", "无尽可以进了，你今天先玩哪个？",
         [("开无尽试试自己能玩到多久", "k"), ("先生存模式推进一档", "q")], "store"),
    ]),
    ("人物换衣服", "选择时装的样子、路线或保留熟悉搭配。", [
        ("蝙蝠和天狗", "蝙蝠面具和天狗面具都能选，你先试哪件？",
         [("先挑造型更合眼缘的", "a"), ("先看哪件词条搭得上", "b")], "store"),
        ("翅膀有新款", "新翅膀到手，你首先想？",
         [("给常用角色换一件看看", "a"), ("先看看其它翅膀还差哪款", "c")], "store"),
        ("还没拿到面具", "刚进游戏暂时没面具，你先做什么？",
         [("继续走生存关把选项打开", "q"), ("先学会常用英雄的基础节奏", "t")], "store hero"),
    ]),
    ("天赋升级前", "实际界面中决定用哪类图标或怎样分配。", [
        ("一列绿一列灰", "天赋页有不同颜色的图标，你先看？",
         [("读一读这次能升级的那项", "management_status_review"), ("先找一个还没玩过的天赋", "i")], "talent"),
        ("金币只够一项", "金币只够升一项天赋，你怎么选？",
         [("让常用天赋再升一级", "g"), ("第一次点个新方向", "i")], "talent level"),
        ("诚心祝祷", "看到诚心祝祷的图标，你会？",
         [("点开读它的效果，再决定是否升", "b"), ("继续升级已经用熟的项目", "g")], "talent"),
    ]),
    ("实际局内升级", "不使用任何实物，关注抽象的选项、取舍与进度。", [
        ("蓝晶撒了一地", "蓝晶在屏幕左边散了不少，你先？",
         [("过去攒经验，想看下次升级", "g"), ("先弄清这片地图有什么明显地标", "w")], "field crystal"),
        ("升级选项弹出", "升级弹出几项技能，你会？",
         [("找和原有搭配接得上的", "b"), ("挑个本局还没见过的", "i")], "level store"),
        ("已到十二三级", "快到中段，等级跳了一格，你更想？",
         [("专注盯住下一个升级节点", "g"), ("看看这轮已经跑了多久", "q")], "blue night store"),
    ]),
    ("不同画面先看哪", "三种可见场景决定先追什么。", [
        ("红光在蓝地上", "红线从深蓝地面扫过时，你先看？",
         [("跟一下红线怎么散开", "a"), ("接着看顶上的时间", "q")], "rays"),
        ("到了黄褐地面", "场景换成黄褐地，你会先看？",
         [("看那一团紫绿光和上关差在哪", "a"), ("找地上蓝晶和能涨的进度", "g")], "sand level"),
        ("火光一闪", "蓝黑树林里一团暖光亮了，你会？",
         [("多看一眼树边的颜色", "a"), ("先看左上的红心", "management_status_review")], "night"),
    ]),
    ("结束后的下一局", "用模式、角色或可见资源产生不同安排。", [
        ("试炼五分钟过完", "五分钟试炼结束，你接着干什么？",
         [("再来一次，继续凑碎片", "c"), ("回角色页换位没玩过的英雄", "i")], "store hero"),
        ("无尽比以前长", "无尽比上次撑久了一点，你接下来？",
         [("再开一轮，试试还能长多久", "k"), ("转回生存模式看看下关", "q")], "store"),
        ("生存提前收工", "生存这局没过，你下一步？",
         [("看看有无资源补一项天赋", "g"), ("保留设置，重来一遍找节奏", "t")], "store talent level"),
    ]),
    ("围绕状态的选择", "读正常局内反馈或看菜单里摸索不同信息。", [
        ("顶部红心和时钟", "左上红心和顶上的时间都在，你先盯？",
         [("先看角色现在还剩几颗红心", "management_status_review"), ("只盯着这次过了多久", "k")], "night rays"),
        ("选人页一排卡", "英雄已经选好，下面还有一排卡，你会？",
         [("打开一张读游戏属性", "navigation_information_review"), ("直接从熟悉配置开始", "t")], "hero"),
        ("一件换另一件", "想把常用装扮换掉，你先动哪件？",
         [("换面具，看看脸的样子", "a"), ("换翅膀，试试是否合旧搭配", "b")], "store"),
    ]),
    ("角色体验回顾", "回忆实际可见的角色气质和虚构机制。", [
        ("艾达作为第一位", "第一次用艾达，哪个更合你胃口？",
         [("红色人物在像素场景里特别好认", "a"), ("她开局就能选，能很快熟悉游戏节奏", "t")], "hero store"),
        ("幻影的样子", "看到代号6B留下幻影时，你记得？",
         [("角色动作一下就认得出来", "r"), ("想试试它和别的天赋搭起来什么样", "b")], "store"),
        ("威斯克的墨镜", "看见威斯克最先想到什么？",
         [("同一幅人物画里的黑衣墨镜", "a"), ("页面上列着他独特的虚构属性", "b")], "hero store"),
    ]),
    ("常看的画面", "分别以时间、颗粒、紫绿图样回顾。", [
        ("时钟边一大块蓝", "俯视画面里什么最容易吸住你？",
         [("暗底上亮着的几团光", "a"), ("时钟一点一点往前走", "f")], "night blue"),
        ("蓝晶与紫环", "看见荒地上有蓝晶和紫圈，你记得？",
         [("散点和空心圈在地上的样子", "a"), ("这些形状让我容易分辨发生了什么", "f")], "field"),
        ("双色沙地", "沙地那轮最难忘的是什么？",
         [("浅褐和紫绿放一块儿的颜色", "a"), ("和夜林像两个不同游戏场景", "w")], "sand night"),
    ]),
    ("实际成长节奏", "比较局内选择、局外天赋和难度推进。", [
        ("升级时挑一项", "局内出现升级选项，最有趣的是？",
         [("以前熟悉的东西又能搭出一套", "b"), ("每次翻出来的新选择令人好奇", "i")], "level store"),
        ("天赋格点亮", "天赋页有一格升上去了，开心的是？",
         [("回到游戏感觉角色长进了", "g"), ("列表亮起新的等级数字", "f")], "talent"),
        ("一档档走", "生存一档接一档，什么最想继续？",
         [("看看后面难度会怎么玩", "w"), ("想把已经亮着的一档做完", "q")], "store"),
    ]),
    ("回到这游戏的理由", "给真实回玩动机与可选模式对应。", [
        ("还想开一次短试炼", "隔天想开试炼，多半是为了？",
         [("五分钟就能玩一轮", "pace_flexible"), ("想凑齐那几块碎片", "c")], "store"),
        ("还想换一身", "想到下一次换装，你期待？",
         [("给同一个角色刷出不同样子", "a"), ("看看另一件面具能和哪种翅膀搭", "b")], "store"),
        ("再玩一局生存", "想到再开生存，你更在意？",
         [("把喜欢的角色再熟练一点", "r"), ("试试没堆过的天赋方向", "i")], "store hero talent"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DSHRS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DSHR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读角色、服装、天赋面板、局内视觉和抽象游戏进度偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="doomsurvivorhorderushsteam", title="末日幸存者：尸潮来袭", game_ids=["steam-4520940"],
    scope="Crazy Studio 的 2026 Steam Windows 单人本体《末日幸存者：尸潮来袭 / Doom Survivor: Horde Rush》。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "试炼、无尽、服装给尚未解锁的玩家留了生存或初始角色等实际可用替换。",
        "只采用本体已上线机制及图像，无真实攻击、武器使用、病原与金钱交易建议。",
    ],
    modes=[dict(id='default', label="末日幸存者：尸潮来袭 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
