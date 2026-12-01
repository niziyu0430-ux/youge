"""Dedicated scenes for the publicly playable Steam Windows Early Access build of Broken Alliance.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'BROKENALLIANCE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STEAM", "简中 Steam 本体和抢先体验说明",
           "https://store.steampowered.com/app/1704180/Broken_Alliance/?l=schinese",
           "确切 Windows 本体名、魔法危机、公开的首批内容、角色自定义、英雄与牌组体系；商品介绍中规划部分须经公告复核",
           "只把已开放内容用于题目"),
    source("EA", "官方发布和抢先体验边界",
           "https://steamcommunity.com/app/1704180/allnews/",
           "2025-01-15 本体开放；序章及清锚第一幕部分、可招募的五名英雄、地图探索资源、当时已可装备神器",
           "2025-01-12、15 对照；并参考 0.0.5 对神器、个别招募任务修正"),
    source("PHOBOS", "火卫第一幕内容更新",
           "https://steamcommunity.com/app/1704180/allnews/#:~:text=Phobos%20Content%20Update",
           "2025-06-03 火卫路线已发布，有独立自定义、英雄和背景、特内布雷周边；全职开发暂停，遭遇战和其他首幕仍属计划",
           "以这次已上线的火卫内容作替换"),
    source("ROAD", "序章森林路段与目标栏",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1704180/ss_803ddeec615e18b7c5e8e9b5119defeb2025f9bd.1920x1080.jpg?t=1794479714",
           "序章的邀请目标、河流、路、城墙和底部资源栏",
           "Steam 产品页当前发布的同 App 简体中文官方实机图"),
    source("BLOCK", "雪地手牌与详情界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1704180/ss_cb7dd365872a9bcb29c6bab29f3bb9e4c40d97ef.1920x1080.jpg?t=1794479714",
           "雪地六角地图、格挡卡、左方解读及耐力消耗值、右侧英雄状态",
           "Steam 产品页当前发布的同 App 简体中文官方实机图"),
    source("STYLE", "自定义外观面板",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1704180/ss_7abefea871a65498f25ec807063f6496bdf8367a.1920x1080.jpg?t=1794479714",
           "角色头像和骑乘预览，发型眼睛肤色脸型附加特征、随机、重设、上一步和下一步",
           "Steam 产品页当前发布的同 App 简体中文官方实机图"),
    source("COAST", "临海的清锚据点",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1704180/ss_b7ae58480445952abbf4bb2e309b06f87d4f193b.1920x1080.jpg?t=1794479714",
           "带岩石、骨骸和塔的临海城镇画面，可见城内建筑高亮及返回地图",
           "Steam 产品页当前发布的同 App 简体中文官方实机图"),
    source("PICO", "皮科参加会谈对话",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1704180/ss_0380979d412ac39c1ac03279f7b56bbd97bccecb.1920x1080.jpg?t=1794479714",
           "序章邀请皮科，在对话中提及休战、和平、自然和生命，继续按钮",
           "Steam 产品页当前发布的同 App 简体中文官方实机图"),
    source("GUILD", "火卫风格魔法公会画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1704180/ss_5a09cd7471386c105d2d530ea2284395be7487a8.1920x1080.jpg?t=1794479714",
           "红月、火山和绿色尖塔，悬停的魔法公会名称与地图返回图标",
           "Steam 产品页当前发布的同 App 简体中文官方实机图"),
    source("CARDS", "活力充沛与选择英雄",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1704180/ss_0fe80d5f5773f603613456be391dd996169aa39b.1920x1080.jpg?t=1794479714",
           "草地六角格、耐力消耗提示、活力充沛的说明、英雄选择和右侧英雄状态",
           "Steam 产品页当前发布的同 App 简体中文官方实机图"),
    source("SPELL", "大地图魔法书",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1704180/ss_28c51749a62fd3d62aacc87e13228a4dca69717d.1920x1080.jpg?t=1794479714",
           "禁忌魔法任务的地图上有魔法书、层级标签、已显示的点燃图标和说明",
           "Steam 产品页当前发布的同 App 简体中文官方实机图"),
    source("GATES", "序章城门",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1704180/ss_afe558d97e9c30e3b4818a817cda141819f0a5ba.1920x1080.jpg?t=1794479714",
           "地图城门、已显示的任务和资源栏；主路边还有青色水晶地景",
           "Steam 产品页当前发布的同 App 简体中文官方实机图"),
]


GROUPS = [
    ("角色外观", "建角时选择怎么快速得到想要的样子", [
        ("头像和骑乘预览", "做指挥官时，头像挺好看，骑乘预览却不搭。你怎么改？",
         [("一点点调到两边都顺眼", "a"), ("随机几次，挑个意外合适的", "i")], "STYLE"),
        ("只够带两项特征", "角色只能选两种额外特征。你会怎么选？",
         [("选能表现人物来历的", "r"), ("选和发型、脸型最搭的", "a")], "STYLE"),
        ("开始序章前", "你给指挥官挑完脸型，还很犹豫。接着做什么？",
         [("换几种眼睛和发型再定", "a"), ("先带这个形象进故事", "q")], "STYLE"),
    ]),
    ("序章地图", "根据会谈目标或场景变化取舍", [
        ("森林岔路", "去邀请奥尼尔三世时，路边有没走过的岔道。你往哪走？",
         [("先去把会谈邀请送到", "q"), ("转进去看看树林后面有什么", "w")], "ROAD"),
        ("临海清锚城镇", "打开清锚的临海城镇，建筑旁就是海。你先看哪边？",
         [("看看亮起的城内建筑", "y"), ("回大地图，沿海找接下来的地方", "w")], "COAST"),
        ("金顶城门", "出城门后，目标方向和路旁能走的空地不同。你先往哪去？",
         [("绕一小段，看看路边的地形", "w"), ("看目标栏，直奔下一站", "navigation_information_review")], "GATES"),
    ]),
    ("对话怎么接", "在角色邀请或剧情和路程之间安排重点", [
        ("绿林里的皮科", "皮科同意去会谈，也谈到保护自然。你会多留意哪句意思？",
         [("他为什么把和平和保护自然连起来", "s"), ("他答应了没有，接着去请下一位", "q")], "PICO"),
        ("奥尼尔三世会谈任务", "去请奥尼尔三世前，你忘了此行的目标。怎么办？",
         [("抬头看任务栏再走", "navigation_information_review"), ("沿已经认出的路先去目的地", "w")], "ROAD"),
        ("清锚开章", "清锚开章出现两件事，招人和推进主线都行。你先做哪个？",
         [("先跟主要剧情走", "s"), ("先找一位新英雄入队", "g")], "EA"),
    ]),
    ("神器与资源", "有限时间里管理地图资源和人物", [
        ("地图资源路边", "冒险地图上看到可收的资源，手头也有任务。你会？",
         [("路过去捡，看看能攒多少", "c"), ("先往任务点走", "q")], "EA"),
        ("拾到第一件神器", "刚找到一件神器，先看看它的作用，还是先把地图探完？",
         [("先在装备里看看它给什么", "b"), ("把它先留着，继续探地图", "w")], "EA"),
        ("想到改变牌组", "加入一位清锚英雄后，你想调整手里的方向。先看什么？",
         [("新英雄给牌组带来什么", "b"), ("队里已有的神器和效果", "management_status_review")], "STEAM"),
    ]),
    ("游戏地图魔法", "在已见的设定与可点页面取舍", [
        ("禁忌魔法任务", "接到禁忌魔法相关任务，书里也有新词条。先去哪看？",
         [("点开魔法书看词条", "p"), ("留在地图上看任务怎么走", "q")], "SPELL"),
        ("红月下的尖塔", "玩到火卫城镇，魔法公会已经亮起。你会怎么逛？",
         [("移到公会上看提示", "y"), ("先欣赏红月和城镇，再回地图", "a")], "GUILD"),
        ("皮科的自然观", "在序章邀请皮科时，他谈起自然。你接下来更想找什么？",
         [("接着找持不同立场的会谈对象", "s"), ("沿森林小路看看皮科生活的地方", "w")], "PICO"),
    ]),
    ("六角格回合界面", "选择读牌、看提示，或尝试手感", [
        ("雪上的格挡牌", "雪地回合里看到没用过的格挡牌。你先看说明，还是继续用熟牌？",
         [("看它的说明和耐力数字", "p"), ("这回合先用拿手的牌", "t")], "BLOCK"),
        ("活力充沛的耐力提示", "出现「活力充沛」时，你会先看哪里？",
         [("先看牌上写的效果", "b"), ("先看右栏队员现在的状态", "management_status_review")], "CARDS"),
        ("变暗的牌", "换了位英雄，一张牌变暗了。你怎么弄明白？",
         [("来回选两位英雄，看看牌有啥变化", "f"), ("先用还亮着的牌，把回合走完", "q")], "EA"),
    ]),
    ("清锚招募", "对队伍人选和剧情任务确定顺序", [
        ("招募一个新面孔", "清锚有几位能招的英雄，你想先认识哪类？",
         [("先找背景故事让我好奇的", "s"), ("先找能带来不同卡牌的", "b")], "EA"),
        ("招募任务遇到岔路", "推进 Jackboot 的招募任务时，正篇也在等你。你先做哪件？",
         [("把招募这件事做完再走", "g"), ("先跟上清锚正在发生的主线", "s")], "EA"),
        ("队伍信息里的变化", "地图队伍页标出了变动的数值。你有空先做一件事。",
         [("看看哪些成员的数值变了", "management_status_review"), ("先把新队员带出去跑一段", "t")], "EA"),
    ]),
    ("换条故事线", "再玩时选角色故事或看已开放地图", [
        ("回到序章", "想重开一段，你会回到会谈路上，还是接着玩清锚？",
         [("回序章，把没细看的会谈补上", "s"), ("直接读清锚的第一幕", "q")], "EA"),
        ("特内布雷周边", "火卫第一幕刚开，特内布雷周围也能逛。你先干什么？",
         [("沿城外路线多看几个地方", "w"), ("先跟火卫的第一幕目标走", "q")], "PHOBOS"),
        ("火卫新指挥官", "换到火卫建新角色，你先想定什么？",
         [("试个和清锚那档差别很大的外观", "a"), ("先做出符合我想象的火卫角色", "r")], "PHOBOS"),
    ]),
    ("像素世界的记忆", "回顾不同区域的视觉与探索感", [
        ("森林走过的路", "回想请奥尼尔三世的那张图，你还记得什么？",
         [("树林间那条弯着走的小路", "a"), ("我为了到城墙边绕过的地方", "w")], "ROAD"),
        ("海边据点一景", "回想清锚的临海城镇，哪处你最能想起来？",
         [("海浪、岩石和地上的骨骸", "a"), ("崖上的屋子和亮起的建筑", "y")], "COAST"),
        ("火卫城的第一眼", "点进火卫的城镇时，哪个东西更抢你的眼睛？",
         [("顶着红月的火山背景", "a"), ("绿光尖塔旁的魔法公会提示", "navigation_information_review")], "GUILD"),
    ]),
    ("跟英雄一起玩", "回想邀请、招募和独立人物的理由", [
        ("皮科答应时", "皮科答应来会谈时，你为哪一点高兴？",
         [("他愿意聊怎么保护自然", "s"), ("又完成了一份邀请", "q")], "PICO"),
        ("清锚英雄入队后", "想起你招进清锚队里的人，最有记忆点的是？",
         [("追过他怎么加入的故事", "s"), ("那次队伍多了种之前没有的牌", "b")], "EA"),
        ("火卫英雄故事", "玩过火卫第一幕后，你最可能为哪件事再打开这档？",
         [("接着了解一名英雄的来历", "s"), ("看看这套英雄能力还能怎么组合", "b")], "PHOBOS"),
    ]),
    ("回忆手牌", "回想一种上手或反馈的乐趣", [
        ("雪地的新牌", "雪地第一次看见格挡牌时，哪件事比较有意思？",
         [("从牌图和说明里搞懂用途", "p"), ("带着它多走几回合才熟起来", "t")], "BLOCK"),
        ("活力充沛出现在手里", "回想手牌里出现「活力充沛」，哪点你更有印象？",
         [("牌的颜色和图案", "a"), ("整页状态随着用牌变化", "f")], "CARDS"),
        ("手牌灰下去", "卡牌因当前英雄用不了而变暗时，你觉得最值得记住的是？",
         [("什么人能用这张牌", "b"), ("自己当时从画面上认出了这个提示", "f")], "EA"),
    ]),
    ("世界怎么留下印象", "分别回想地图、开场与故事设定", [
        ("诸方会谈", "想到序章的会谈邀请，你更喜欢哪个部分？",
         [("跑过几张不一样的地图找人", "w"), ("听出不同的人为什么愿意来谈", "s")], "PICO"),
        ("魔法危机", "这个世界因过度使用魔法而碎裂。玩过以后，你还惦记什么？",
         [("这一设定怎么影响几个阵营的关系", "s"), ("这里的地形和奇幻生物长什么样", "a")], "STEAM"),
        ("火卫与清锚两个视角", "玩过火卫那一章后，你最想和清锚那档比较什么？",
         [("两边的人怎样看同一件事", "s"), ("两边的城镇和英雄长什么样", "a")], "PHOBOS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BROKENALLIANCES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'BROKENALLIANCE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="按公开本体已玩到的序章、清锚和火卫游戏场景出题。开发者曾宣布全职开发暂停，整套剧情、其他阵营战役、遭遇战、完全配音和联机均不作为已实现。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="brokenalliancesteam", title="破碎联盟", game_ids=["steam-1704180"],
    scope="2025 年 1 月 15 日公开的 Windows 抢先体验本体，取实装序章、清锚第一幕已开放内容和 2025 年 6 月上线的火卫第一幕。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "清锚对应 Anchorage，火卫对应已上线第一幕的 Phobos；天堂和锻炉只作为序章所见的虚构阵营。",
        "每个题位至少一个清锚或序章的常规实玩场景；不依赖高阶内容、另一阵营或特定结果。",
    ],
    modes=[dict(id='default', label="破碎联盟 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
