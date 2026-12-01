"""火柴人征战异世界：开局只有一把刀 Steam 本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'STICKSTR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《火柴人征战异世界：开局只有一把刀》简中正式本体",
           "https://store.steampowered.com/app/2924170/?l=schinese",
           "LGaoGame 和 Gamersky Games 的 Windows 单人本体；城镇送信、护送货物、酒馆招募、食水/休息/士气、各区域采集。",
           "保留已公开本体实装，不拿页面中的未来列表作事实。"),
    source("PATCH", "LGaoGame 的 Steam 已发布公告",
           "https://steamcommunity.com/app/2924170/allnews/?l=schinese",
           "v0.3.2 2026-09-17；公告确认任务提示、商店经过调整、地图改进和实体坐骑。",
           "不要求玩家用更晚机制；只采用已公开项目。"),
    source("MOUNT", "LGaoGame 正式坐骑系统更新",
           "https://store.steampowered.com/news/app/2924170/view/686362177252098094?l=schinese",
           "2025-10-30 实装，白翼镇训练师，坐骑影响大地图移动速度。",
           "坐骑属虚构游戏表现，出题不涉及现实动物训练或驾驶。"),
    source("FIRST", "TapTap 实际玩家的 Windows 正式版经历",
           "https://www.taptap.cn/moment/698170675059232246",
           "2025 玩过版本的马车开场、恢复人身主线、早期酒馆、队友职业、磨坊、野外资源、村镇任务和庆典。",
           "只采用亲历描述，与商店和截图交叉；忽略攻略建议和后续猜测。", "firsthand"),
    source("TALK", "官方实机：草地与人物对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2924170/ss_0e2ca2418ee765943905ee239d5cd3211eb52df0.1920x1080.jpg?t=1795000642",
           "人物配置、绿色背景和占屏下方的纸面对白。",
           "此 App 本体官方截图，只取对应游戏情境和可见信息。"),
    source("TWIL", "官方实机：暮色村",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2924170/ss_753f29dda5086b47c25f51b376cb073a7fe98ab5.1920x1080.jpg?t=1795000642",
           "暮色村名牌、蓝紫地图背景、篝火暖光、可见状态与小地图。",
           "此 App 本体官方截图，只取对应游戏情境和可见信息。"),
    source("SHOP", "官方实机：商店货架和背包",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2924170/ss_8be465a20999fe47c4b1fba83cbe315384fa1bd1.1920x1080.jpg?t=1795000642",
           "可以看见食物、材料分类与买卖双方的方格；中间是已选物品。",
           "此 App 本体官方截图，只取对应游戏情境和可见信息。"),
    source("TAVERN", "官方实机：酒馆人物",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2924170/ss_825cb45abd519bad16ed7f8438ed78ec5bd48305.1920x1080.jpg?t=1795000642",
           "酒馆人物头像、人物说明、碗和酒杯图样、离开按钮。",
           "此 App 本体官方截图，只取对应游戏情境和可见信息。"),
    source("MILL", "官方实机：磨坊和米饭制作页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2924170/ss_8139282dcc152a216d02cb6871d5974b2b49b078.1920x1080.jpg?t=1795000642",
           "菜单列出多种虚拟食品及单次制作数量，米饭和需求的图标可见。",
           "此 App 本体官方截图，只取对应游戏情境和可见信息。"),
    source("MAP", "官方实机：世界地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2924170/ss_82f4f09a857733046daa375d5195d2b184c470f0.1920x1080.jpg?t=1795000642",
           "圆丘与成片白山，河流、道路、城镇名与海岸。",
           "此 App 本体官方截图，只取对应游戏情境和可见信息。"),
]


GROUPS = [
    ("开场在异乡", "选玩家最初对剧情、角色和眼前世界的兴趣", [
        ("马车醒来", "开篇从马车上醒来，你更想先弄明白什么？",
         [("这一段为什么会落到主角身上", "s"), ("异世界哪个地方能先去逛", "w")], "FIRST PC"),
        ("火柴人与其他人", "刚发现自己在异世界是火柴人，你会？",
         [("注意别的人怎么认我", "r"), ("先试着在这个世界走一走", "w")], "PC"),
        ("恢复人身", "得知主角想恢复人身，你最想做什么？",
         [("接着追故事里的原因", "s"), ("先接几件城镇日常认识人", "q")], "FIRST PC"),
    ]),
    ("接哪件小事", "早期真实跑腿、递送与对话", [
        ("第一封信", "城里有人托你送信，眼前还没逛完。",
         [("现在就顺着这封信找人", "q"), ("先看看城里其他人有什么话", "r")], "PC"),
        ("送信还是送货", "在城镇里碰见两种差事，你想先接？",
         [("接送信，去认一认收信人", "r"), ("接护送货物，看路上会经过哪儿", "w")], "PC"),
        ("纸面的对白", "草地上跳出一段对白，你会？",
         [("把人物这段话读完", "s"), ("看清这条事提到的地方，再继续", "q")], "TALK PC"),
    ]),
    ("酒馆有认识的人吗", "用真实招募面板写角色与队伍关注", [
        ("酒馆头像", "酒馆一排头像，你先点哪位？",
         [("先点眼缘最好的那位", "r"), ("先翻自己队伍最缺的那类", "y")], "TAVERN PC"),
        ("人够用了", "队伍已够用，酒馆里还有没聊过的人。",
         [("看看他们的介绍再走", "s"), ("不加人，带现有队伍继续走", "pace_flexible")], "TAVERN PC"),
        ("组队后第一件事", "带上刚认识的酒馆新人后，你先做？",
         [("核一下队里的物资", "management_status_review"), ("找个附近地方一起走走", "w")], "PC TAVERN"),
    ]),
    ("食和水怎么看", "库存与旅程之间的取舍", [
        ("商店分栏", "摊开商店和背包两面，你想先看哪块？",
         [("先看食物够用多久", "y"), ("先看这座城有哪些少见东西", "c")], "SHOP PC"),
        ("买完吃的", "离开铺子前，食物添好了，你接着看？",
         [("看看水还缺不缺", "management_status_review"), ("看看地图下一站离多远", "navigation_information_review")], "PC SHOP MAP"),
        ("士气走低", "野外走了一圈，发现队伍士气低了。",
         [("先找地方休息再继续", "pace_flexible"), ("先查看每个人的状态", "y")], "PC TWIL"),
    ]),
    ("磨坊里做什么", "游戏菜单、虚构物品产生和库存作不同决策", [
        ("米饭选好", "磨坊页里已经选中米饭，你接下来？",
         [("按现在的数量做一点", "y"), ("先翻下面还有哪些东西能做", "i")], "MILL"),
        ("哪一格先翻", "仓里有些材料，磨坊又能制作。",
         [("先对一下已攒的材料", "c"), ("先挑一个还没用过的制作条目", "i")], "SHOP MILL"),
        ("挑过产地", "采来的东西变多了，你先怎么分心？",
         [("翻一翻哪些能在磨坊用", "b"), ("记住这些东西从哪个镇附近来", "w")], "PC MILL"),
    ]),
    ("大地图怎么读", "保持不需要版本后段的寻路和风景价值", [
        ("隔着一道河", "大地图上看中一个城，中间隔着河。",
         [("先看图上哪条路通过去", "navigation_information_review"), ("先看看沿河还有什么地名", "w")], "MAP"),
        ("暮色村边上", "暮色村的字露在蓝紫地图上，你会？",
         [("走近看看村子", "w"), ("先停在暖光里看当前状态", "h")], "TWIL"),
        ("山边小路", "在大图看到雪山贴着一条路，你先想？",
         [("这一路能走到哪些新镇", "w"), ("手上哪件差事正好去这个方向", "q")], "MAP PC"),
    ]),
    ("旅程怎么提速", "老本体普通补给给坐骑版本作替换", [
        ("白翼镇遇训练师", "在白翼镇看见坐骑训练师，你会？",
         [("聊一聊现在哪些能当坐骑", "c"), ("先去镇里办自己原来的事", "q")], "MOUNT"),
        ("第一次有坐骑", "真拿到坐骑之后，你想先去哪里？",
         [("去远点的熟路试试大地图速度", "t"), ("去一片以前懒得去的新地方", "w")], "MOUNT MAP"),
        ("队伍大图一齐走", "长路上还能往前，队伍也有休息入口。",
         [("先停一会看人都怎样", "management_status_review"), ("先赶到最近的村再整理", "q")], "PC MAP"),
    ]),
    ("背包要留什么", "在真实图标、资源和队伍构成间形成小取舍", [
        ("野外看见两种资源", "村外同时看见果子和矿物，你先去哪个？",
         [("看看那片新鲜的果子", "h"), ("看看现在能收哪种矿物", "c")], "PC"),
        ("材料和吃的分开", "商店那两栏材料和食物都值得看看。",
         [("先看食品能不能补队伍", "y"), ("先看看有没我一直想存的料", "c")], "SHOP PC"),
        ("酒馆离开前", "点离开酒馆之前，你还想做一件事。",
         [("再看一个没聊过的头像", "r"), ("带着现有的人去接差事", "q")], "TAVERN PC"),
    ]),
    ("回想自己在异世界的身份", "角色、开篇和自己行动形成不同回忆", [
        ("马车之后", "想起马车开局，你最记得哪一段？",
         [("人被带去异世界那段", "s"), ("下车后第一次自己找方向", "w")], "FIRST PC"),
        ("火柴人模样", "回想主人公的火柴人画风，最有意思的是？",
         [("它和别的角色放一起的落差", "a"), ("我像用全新身份逛一座城", "r")], "PC TALK"),
        ("身世起头", "回忆主线刚让你找回人身时，想起什么？",
         [("普通开头慢慢有了目标", "s"), ("我那时就想先去逛别的小镇", "w")], "FIRST PC"),
    ]),
    ("回想镇子与队伍", "用确切已经碰到的经营、场景与同伴", [
        ("第一张酒馆名单", "回想第一次翻酒馆名单，最喜欢什么？",
         [("可以在人堆里找合自己眼缘的", "r"), ("终于有人跟着一起旅行", "o")], "TAVERN PC"),
        ("货架的细节", "回想商店那一格格图标，你记得？",
         [("某个食物图画很好认", "a"), ("凑出够下一段用的补给", "y")], "SHOP"),
        ("那次夜里停下", "想起暮色村外停过脚，你还记得哪样？",
         [("蓝紫夜色里一点暖光", "a"), ("我记清了村口和路在哪", "w")], "TWIL"),
    ]),
    ("回想自己往哪去", "确切地图、送信与坐骑，按经历做选择", [
        ("地图上河从城边走", "想起世界地图，你最先记起？",
         [("那条弯弯的大河和旁边的峰", "a"), ("一些渐渐连成路线的小镇", "w")], "MAP"),
        ("送信走完", "想起送完一封游戏里的信，有意思的是？",
         [("又认识了一个镇上的人", "r"), ("顺利把接来的差事做到了结尾", "q")], "PC"),
        ("上坐骑后", "回想第一次坐骑赶路，什么印象更清？",
         [("突然想去稍远的地方了", "w"), ("养成有了一个看得见的成果", "g")], "MOUNT"),
    ]),
    ("回想忙活的理由", "日常、阵容和虚构制作回看保持分明", [
        ("自做米饭", "想起在磨坊点过制作，你最喜欢？",
         [("栏里的材料真派上用场了", "g"), ("以后知道另一样东西能怎么做", "b")], "MILL"),
        ("想过怎么照顾队伍", "回看刚带一队人走时，最有成就的是？",
         [("想去的路上大家状态一直稳", "y"), ("遇见的人慢慢认得清谁是谁", "r")], "PC TAVERN"),
        ("绕路但不后悔", "想起某次没走原定路线，你为什么乐意？",
         [("路边采到了这一带的东西", "c"), ("第一次看见小镇另一边", "w")], "PC MAP"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'STICKSTRS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'STICKSTR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只讨论这个异世界游戏里虚构的出行、队伍与菜单选择，不把做法迁移到现实。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="stickmanstrikessteam", title="火柴人征战异世界：开局只有一把刀", game_ids=["steam-2924170"],
    scope="LGaoGame 原生 Windows 单人本体已普及的任务、城镇、酒馆组队、食水菜单、磨坊、地图和实际发布的坐骑",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "2025-04-30 是 Steam 正式本体商店日期，简中全名如题，通称《火柴人征战异世界》，英文 Stickman Strikes: Conquer Fantasy World。2026-09-17 官方公告 v0.3.2。",
        "旧商店页同时包含早期标签和未来清单。仅采用逐项有对应产品说明、实机、已发布公告或实际玩家体验的机制。",
        "所有食材、磨坊和坐骑为游戏内对象；不提供现实武器/生存方法，也不需打完任何后期剧情。",
    ],
    modes=[dict(id='default', label="火柴人征战异世界：开局只有一把刀 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
