"""Dedicated scenes for Stingbot Games' Windows release of Keeper's Toll.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'KEEPERSTOLL_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STEAM", "Steam 简中正式产品页",
           "https://store.steampowered.com/app/2002220/Keepers_Toll/?l=schinese",
           "发布、六名角色名和专有天赋进阶、反复开局、正式 Windows、简中",
           "2024-10-28 起正式发行"),
    source("RENAME", "开发商同 App 抢先体验更名记录",
           "https://store.steampowered.com/news/posts/?enddate=1694125701&feed=steam_community_announcements",
           "Soul Survivors 与 Keeper's Toll 的同 App 更名，旧版存档命名",
           "题干不用早期抢先体验特有界面"),
    source("ACH", "Steam 本体成就与收藏",
           "https://steamcommunity.com/achievements/2002220",
           "收集灵魂、地下墓穴奶酪、知识收集、诅咒祭坛等真实游戏动作",
           "用作玩法佐证而非成就门槛"),
    source("PLAY", "prpl_mage Steam 正式版实玩记录",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3381068616",
           "知识菜单的通用奖励、图标锁、Linden Forest 与地下墓穴等地图、篝火/诅咒/商人、场景中的奶酪和藏品",
           "仅取有互证的玩家本人所见，不采用文内猜测和计时", "firsthand"),
    source("SHRINE", "Stingbot Games 1.1.0 实装公告",
           "https://store.steampowered.com/news/app/2002220/view/1789580505278600",
           "Spirit Shrines 能以游戏金币或经验选择一项别职业能力，互证 2025 年回顾公告",
           "1.1 后见到祭坛才答，可用普通本体替题"),
    source("V12", "Stingbot Games 1.2.0 实装公告",
           "https://store.steampowered.com/news/app/2002220/view/1811138915364775",
           "全职业设置中的双摇杆开关，罗斯勇士暮色骑士皮肤与附带玩法",
           "仅按 1.2 后，作为替题"),
    source("V13", "Stingbot Games 公开更新记录",
           "https://steamcommunity.com/app/2002220/allnews/?l=english",
           "1.3.0 亡灵法师 Hollow Flame、暂停统计。1.3.1 新增升级粒子开关。2026-01 开发商回顾城堡正式版全室内",
           "仅 Steam 更新后已证实选项"),
    source("ROSTER", "六职业选择页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2002220/ss_190c09e045661d689334ff9b6e6ca89053cf7dd6.1920x1080.jpg?t=1771810545",
           "逐一显示职业图标、专属介绍和属性倾向，下方确认按钮",
           "Steam Windows 全版本商品页的本体游戏画面，按确切面板和后方地点核对"),
    source("LEVEL", "选关页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2002220/ss_72ca27d02abdcf13b553c41fdfb2b4a99aa44ca4.1920x1080.jpg?t=1771810545",
           "Linden Forest 文案和场景图、关卡选择与开始，各地点有进度图标",
           "Steam Windows 全版本商品页的本体游戏画面，按确切面板和后方地点核对"),
    source("SHOP", "局内商人界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2002220/ss_c1b917e7cfa833f7a0e4eab0cbf60aa50dc73bf2.1920x1080.jpg?t=1771810545",
           "金币、数个可买条目及具体价格，Buy 和 Finish，悬停显示 Inferno Boots 说明",
           "Steam Windows 全版本商品页的本体游戏画面，按确切面板和后方地点核对"),
    source("TALENT", "烈焰术士天赋树",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2002220/ss_c6076e19d81a82c885e2f7465842e5165672970f.1920x1080.jpg?t=1771810545",
           "各职业可切换、烈焰术士经验、加点节点、购买与返还",
           "Steam Windows 全版本商品页的本体游戏画面，按确切面板和后方地点核对"),
    source("SKILL", "知识菜单技能页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2002220/ss_772f26df93fb167763141c1451db1d2a6bb41bf1.1920x1080.jpg?t=1771810545",
           "跨职业知识技能、点数图标、不同等级、购买与返还",
           "Steam Windows 全版本商品页的本体游戏画面，按确切面板和后方地点核对"),
    source("FOREST", "林间像素玩法",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2002220/ss_84fb08ce664059e5f8552184b5922ca91b5b06a5.1920x1080.jpg?t=1771810545",
           "树精、林地、发亮的游戏灵魂、人物职业图标、等级以及右上金币和事件地毯",
           "Steam Windows 全版本商品页的本体游戏画面，按确切面板和后方地点核对"),
    source("RAIN", "雨中圆形关卡画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2002220/ss_18415cfa545d4fd9edf90e71455784c48ace6634.1920x1080.jpg?t=1771810545",
           "圆形雨中庭台、顶上计时、元素条和底部等级",
           "Steam Windows 全版本商品页的本体游戏画面，按确切面板和后方地点核对"),
    source("HALL", "城堡窗中的金光",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2002220/ss_5cbacdf6adf297b420469ad3edfb2975fbfd75f2.1920x1080.jpg?t=1771810545",
           "大厅排窗、红色地面和灯光，能读角色等级与时间",
           "Steam Windows 全版本商品页的本体游戏画面，按确切面板和后方地点核对"),
    source("LAVA", "熔岩边的像素关卡",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2002220/ss_b98a6b69c168e4188e0449cba57c62b4589cfa86.1920x1080.jpg?t=1771810545",
           "热色熔岩与竖石，诸灵魂/效果、计时及等级条",
           "Steam Windows 全版本商品页的本体游戏画面，按确切面板和后方地点核对"),
]


GROUPS = [
    ("选择英雄", "用正式本体职业与角色页决定开局", [
        ("第一次确认职业", "选人页底下有职业介绍。你先读更多角色，还是选中一个就开？",
         [("多看几位的特点再确认", "p"), ("挑第一眼喜欢的，直接开局", "r")], "ROSTER"),
        ("烈焰术士之后", "一局烈焰术士结束，下局你想怎样选人？",
         [("继续用他，把熟悉的手感再练一局", "t"), ("换影之僧侣，试试不一样的机制", "i")], "STEAM"),
        ("罗斯勇士的另一副样子", "罗斯勇士已经解锁暮色骑士，你开新局时怎么选？",
         [("换暮色骑士，试试它的变化", "i"), ("留普通罗斯勇士，把顺手的玩法再走一遍", "t")], "V12"),
    ]),
    ("从哪张图开始", "按熟悉的地图、图文或关卡完成度选", [
        ("Linden Forest 选关图", "选关页停在 Linden Forest。你会先读中间那段，还是直接进？",
         [("先读这片林地为什么变样", "s"), ("先点开始，进去看看林地是什么样", "w")], "LEVEL"),
        ("下一张图亮了", "林地玩过了，选关页有新地图亮起。现在你去哪里？",
         [("进新地点，看看有什么新情况", "w"), ("回熟悉的林地，试下刚选的职业", "t")], "LEVEL"),
        ("城堡和地下墓穴", "选关页能去城堡，也能回地下墓穴。你这局想去哪里？",
         [("先去看看没熟悉的城堡室内", "w"), ("回地下墓穴补刚错过的东西", "c")], "PLAY"),
    ]),
    ("天赋点投哪", "用已有点数决定集中或拆分成长", [
        ("术士天赋分岔", "烈焰术士的天赋树亮了新节点，你也还能加常用那项。你点哪？",
         [("多加一级常用天赋", "g"), ("先开新节点，想试一下差别", "b")], "TALENT"),
        ("返还前先想一件事", "职业天赋页能返还点数。这次打算改几项，你怎么做？",
         [("先把新想法分进两条分支", "b"), ("照原来的点法，只换掉用得最少的一项", "t")], "TALENT"),
        ("共通知识页", "知识点只够先买一项，你怎么取舍？",
         [("选平时总能用上的通用加成", "g"), ("选没试过的，下一局看变化", "i")], "SKILL"),
    ]),
    ("看见商人了", "根据游戏内金币和商品决定是否使用", [
        ("金币还有余地", "局内商人摆了几个不同价格的道具。你先干什么？",
         [("买一个确定用得上的", "b"), ("关掉商店，把金币留到以后", "management_status_review")], "SHOP"),
        ("先看靴子还是别的", "选中游戏商人那双靴子，能读到它会留火焰特效。你会？",
         [("这局买来看看效果", "i"), ("先比较旁边更便宜的那件", "management_status_review")], "SHOP"),
        ("宝图提示当前的方向", "买过一次商人的宝图后，这次屏幕上有宝箱方向提示。你会？",
         [("照提示先去看看藏了什么", "c"), ("接着当前这一段，回头再找", "q")], "PLAY"),
    ]),
    ("局内事件和收藏", "面对确认的可选目标决定花时间吗", [
        ("途中看到诅咒祭坛", "跑这一局时遇到诅咒祭坛，你要停吗？",
         [("开一次，试试这局带新限制是什么感觉", "i"), ("先不碰，把当前一局照常玩完", "q")], "PLAY"),
        ("墓穴中的奶酪", "你在地下墓穴看到能捡的奶酪，原先正往另一侧走。怎么选？",
         [("绕过去拿那块奶酪", "c"), ("按刚才的方向继续，看下一个地方", "w")], "ACH"),
        ("一地发光的灵魂", "刚经过林地，地上掉了一片发光的灵魂。你先去哪？",
         [("折回去捡一捡，先把这一等级升上去", "g"), ("先顺这边多走一点，等会儿回头", "w")], "FOREST"),
    ]),
    ("一局里想试什么", "在选能力、书卷挑战和升级之间定一次玩法", [
        ("升一级后的选项", "林地升了一级，当前的常用能力还可升，同时有没试过的被动。选哪个？",
         [("把常用能力堆到更熟的等级", "g"), ("试试刚看到的那种被动效果", "b")], "PLAY"),
        ("只能拿一项的神龛", "灵体神龛能选一个异职业能力。你会选怎样的？",
         [("先照自己这局成形的搭配去选", "b"), ("挑这个职业平常碰不到的能力", "i")], "SHRINE"),
        ("知识书卷要做哪条", "知识页有已开的书卷，旁边还有锁着的挑战。下一局你会？",
         [("挑一个想补的书卷目标", "c"), ("暂时不管这些，照自己的节奏跑一局", "pace_flexible")], "PLAY"),
    ]),
    ("关注哪项画面反馈", "主动观察 HUD 或选版本内实际设置", [
        ("林地底下的等级条", "正在林地走，屏幕底部的等级条和角落的金币都在。你盯哪块？",
         [("看还差多少升一级", "g"), ("看金币够不够下次逛商人", "management_status_review")], "FOREST"),
        ("暂停显示这轮总量", "这局暂停菜单能看到总伤害，你会怎么用它？",
         [("看一眼，给下次对比留个印象", "game_recording"), ("直接继续，先把这段走到头", "pace_flexible")], "V13"),
        ("升级火星太抢眼", "升级时有火星效果，设置里能单独关掉。你怎么设？",
         [("关掉它，画面看清些", "management_status_review"), ("留下，升上去那刻更有感觉", "a")], "V13"),
    ]),
    ("结束一局后", "不同按钮、场景和接着玩的动作", [
        ("林地结束一次", "林地这局结束，你回到菜单第一件事做什么？",
         [("给刚玩过的职业看天赋", "g"), ("去选关，试试自己还没打过的地图", "w")], "STEAM"),
        ("又开始前换操作", "你习惯一种移动方式，设置里也能开双摇杆。新一局开始前会？",
         [("打开试一局，再看顺不顺手", "i"), ("保留原操作，先把这个角色熟悉了", "t")], "V12"),
        ("篝火旁还有条件", "打完一张图后，你遇到篝火边还能继续挑战的选项。愿意继续吗？",
         [("继续，看看多出的限制会怎样", "t"), ("就停在这，再开一局熟悉的图", "pace_flexible")], "PLAY"),
    ]),
    ("回想是哪一个地方", "视觉氛围与路线空间", [
        ("记住林地的第一眼", "第一次进林地，你记住什么？",
         [("到处亮着灵魂光点的树影", "a"), ("绕了几圈才记熟的空地和树", "w")], "FOREST"),
        ("第一次进城堡厅", "回想城堡里排成一列的窗，你记得哪边更清楚？",
         [("窗灯照在红地面上的颜色", "a"), ("自己从大厅进出时找过的方向", "navigation_information_review")], "HALL"),
        ("熔岩色的场景", "熔岩边那张图里，哪个画面你比较忘不掉？",
         [("整块亮橙的地形和远处竖石", "a"), ("角色旁一闪一闪的技能光", "f")], "LAVA"),
    ]),
    ("各职业留了什么", "从角色、风格与个人成长回顾", [
        ("人物介绍看了很久", "想到选人页的那排职业，你更先想起什么？",
         [("每个人像从哪来的，像谁的故事", "s"), ("指向不同玩法的职业说明", "b")], "ROSTER"),
        ("烈焰术士天赋点亮", "烈焰术士的树已经被你点亮一些，什么最有成就感？",
         [("这几项能力终于被我配到一起", "b"), ("原本只有一点点，现在练了好几条", "g")], "TALENT"),
        ("亡灵法师另一种召唤", "玩过点燃 Hollow Flame 的亡灵法师后，哪点留在你脑里？",
         [("骷髅变成南瓜头的那一刻", "a"), ("原来同一位角色还能换种玩法", "i")], "V13"),
    ]),
    ("游戏收集", "在早期掉落、中期书卷和局内小插曲中回想", [
        ("灵魂刚拾起来", "回想刚把一地灵魂捡起来时，什么让你想再走一圈？",
         [("看见等级往上跳了一次", "f"), ("还想把周围遗漏的都收回来", "c")], "ACH"),
        ("一本书卷变得能看", "发现一本新知识书卷后，什么让你更想继续？",
         [("想把没开的书再补几本", "c"), ("可以给所有职业解锁更多选择", "y")], "PLAY"),
        ("地图里找到小东西", "想到自己特意去拾过地下墓穴的奶酪，你喜欢哪点？",
         [("绕一圈，真给我找到了这个东西", "c"), ("这张阴森的图居然藏着奶酪", "a")], "ACH"),
    ]),
    ("下次最想回去做什么", "回顾玩法时间、关卡记录和取舍偏好", [
        ("林地再来一次", "回想你在林地磨过的一局，再开时你希望有什么不同？",
         [("用熟悉的职业，把这局走得更顺", "t"), ("试个没认真玩过的英雄", "i")], "STEAM"),
        ("雨里的圆台", "回想在圆形石台上的那段，你更想再体验什么？",
         [("雨幕落在那座圆石台上的样子", "a"), ("看着倒计时和等级记住自己到哪了", "game_recording")], "RAIN"),
        ("商人不买的一趟", "有一局你一路没从商人买东西。回头想，什么让这段值得记？",
         [("看看自己靠现有能力能走多远", "t"), ("终于可以把金币一路留到后面", "management_status_review")], "PLAY"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'KEEPERSTOLLS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'KEEPERSTOLL_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="题位优先保留选人、普通关卡、可见菜单、金币、收藏与成长等本体体验。后续内容仅问已经玩到的玩家。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="keeperstollsteam", title="守护者之魂", game_ids=["steam-2002220"],
    scope="Stingbot Games 的原生 Windows 单人本体，2024-10-28 正式发行。少量替题使用 1.1 至 1.3.1 已上线功能或通关后形态。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "英文名 Keeper's Toll。Soul Survivors 是同 App 抢先体验旧名，官方 2023 年改名记录可查。另有独立发行的 Soulstone Survivors。",
        "版本以各题来源为准。仅描述虚构游戏谜题、菜单和特效，不映射现实操作。",
    ],
    modes=[dict(id='default', label="守护者之魂 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
