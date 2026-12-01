"""反制先锋：现代无人机战场 Steam Windows 1.2.0 界面及场景问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CPIONEER_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam 官方 Windows 单人商店",
           "https://store.steampowered.com/app/3379880/Pionery_kontrmer_Sovremennoe_pole_boya_dronov/?l=schinese",
           "正式简中名，Windows 单人、简中界面字幕、统计、排行榜、成就。发行方描述含晴天、大雨、大雾、大雪。",
           "天气用于图像和听感；不假定可自由切换天气。"),
    source("MENU", "Steam 官方新闻 2025-01-02 v1.2.0",
           "https://store.steampowered.com/news/posts/?enddate=1735837458&feed=steam_community_announcements",
           "本 App 公告 gid 1786573931072727，加了主界面、设置菜单和入门关。",
           "不声称确有任一设置子项。"),
    source("PATCH", "Steam 官方本 App 更新列表 v1.1.6–v1.2.0",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v0002/?appid=3379880&count=30&maxlength=1300&format=json",
           "1.1.7 记载人物职业图标和脚步空间声问题，1.1.6 说修复部分 Steam 统计重复和重开的人物状态显示。",
           "脚步仅作听感，不保证音频修正方式或保存特定阶段。"),
    source("STAT", "Steam 本 App 官方成就数据",
           "https://api.steampowered.com/ISteamUserStats/GetGlobalAchievementPercentagesForApp/v0002/?gameid=3379880&format=json",
           "公开 Steam 成就和商店功能有确证。",
           "不用成就项目名称、条件或比率。"),
    source("DAY", "Steam 明亮草地 James 镜头",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3379880/ss_d608e4cd25bab6040b83e8cff71e3df41cd8f5a7.1920x1080.jpg?t=1734998406",
           "阳光、地面草簇、角色背影，William、Tom 头上名牌，左下 James / Key Guide，右侧队伍列表。",
           "只说在静态画面可看到，不赋予人物任务或数值用途。"),
    source("AIR", "Steam 第三人称远景 Drone 1 图像",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3379880/ss_46b3bef5b5fb350e9f32f3ae23eaae74b4712575.1920x1080.jpg?t=1734998406",
           "另一机位，左下 Drone 1、彩条和 Key Guide，可见人物名牌、土色坡面、远处树线和房屋。",
           "机位用于观看与界面辨认。"),
    source("RAIN", "Steam 灰蓝雨景 James 画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3379880/ss_5ab8a27f32b5bb48354fb8ecc6454f3f75f73912.1920x1080.jpg?t=1734998406",
           "雨线、阴天色调、湿亮地面与树影，图内名牌 Tom、John、Jack，左下 James，右有短列。",
           "仅用场景画法，不把能见度联系现实行动。"),
    source("INTROART", "官方实机预告中的道路与背景色",
           "https://video.akamai.steamstatic.com/store_trailers/3379880/794255/33f550aee0debf61a8beeddc86b288748f8530f6/1750845556/hls_264_master.m3u8?t=1734323217",
           "00:00.5–00:18.5 的远树、村屋、明雾变化。",
           "旧素材只证场地外观，不认为是 1.2.0 新增入门关。"),
    source("FIN", "官方实机预告结束提示示例",
           "https://video.akamai.steamstatic.com/store_trailers/3379880/794255/33f550aee0debf61a8beeddc86b288748f8530f6/1750845556/hls_264_master.m3u8?t=1734323217",
           "01:09.5 和 01:18.5 游戏上方可见 Game Over 字样；人物视角的界面还保留。",
           "不描述结束原因或额外按钮。"),
    source("CN", "Steam 官方预告带简中状态文字",
           "https://video.akamai.steamstatic.com/store_trailers/3379880/800635/0dc221fb4f1066c401972616e603113172aa9e5a/1750845558/hls_264_master.m3u8?t=1734323099",
           "约 01:00.5–01:06.5 上面有简中简短状态，左下与右侧有彩色条。",
           "只问提示语言、读法、颜色和注意力。"),
]


GROUPS = [
    ("打开后先去哪", "主菜单真实入口及如何安排上手", [
        ("两个入口", "第一次打开有入门关的版本，你先进哪？",
         [("先去设置，看看能改哪些东西", "navigation_information_review"), ("先进新手关，熟悉画面", "t")], "MENU"),
        ("更新后返回", "上次打开就进场，现在多了主界面。你这次怎么开始？",
         [("在菜单里看看这次多了什么", "w"), ("直接进游戏，到里面再看", "q")], "MENU PATCH"),
        ("后来才知道有入门", "普通内容玩过一回，才发现有入门关。你怎么安排？",
         [("补一遍入门，从头认一下画面", "t"), ("接着玩平时那一段，入门留到以后", "pace_flexible")], "MENU DAY"),
    ]),
    ("游戏里的按键说明", "一个确证的帮助入口，不含真实操作", [
        ("左下的按键说明", "初进场，左下有个按键说明。你会打开吗？",
         [("先打开，认一下这页", "navigation_information_review"), ("先看人物和状态栏，有不懂的再开", "pace_flexible")], "DAY"),
        ("机位名字换了", "切到写着 Drone 1 的画面，左下还有帮助。你先做什么？",
         [("看看帮助页的标题，认清这是另一个界面", "navigation_information_review"), ("先靠屏幕上原有的标签适应画面", "f")], "AIR DAY"),
        ("没见过的角色标志", "名字边出现了个陌生图标。你怎么做？",
         [("看看游戏说明有没有提到", "navigation_information_review"), ("记住外形，遇见同样的再留意", "f")], "PATCH DAY"),
    ]),
    ("先认名条还是人", "认识虚构的人物、名字、标志和状态区", [
        ("左下是 James", "画面下方写着 James，右边排着一列名字。你先看哪里？",
         [("把左下的名字和眼前人物对上", "r"), ("扫一遍名单，认一下这一段都有谁", "management_status_review")], "DAY"),
        ("William 名字边的星", "William 名字边有一颗星。你更喜欢怎么认人？",
         [("先记星标，下一回容易认", "navigation_information_review"), ("先记名字，顺便记住 Tom", "r")], "DAY AIR"),
        ("雨里的短名单", "雨景右边只露出几个名字。你会怎么读？",
         [("先对一遍短名单，再看画面", "management_status_review"), ("看场上人物头顶的字，挨个认", "r")], "RAIN"),
    ]),
    ("在明暗场景里怎样看", "天气画面观察和留图的真实区别", [
        ("雨景里的暗色", "到了灰蓝色雨景，树和人物都比刚才暗。你想怎么适应？",
         [("先接着玩一段，习惯画面", "a"), ("这场完了去设置看一眼，再决定要不要改", "navigation_information_review")], "RAIN MENU"),
        ("雾盖住了背景", "刚见过浅黄色的草地，又看到灰雾进来。你想做什么？",
         [("用截图留一下两处色调", "game_recording"), ("把注意力放到下一幕，想看还有什么天气", "w")], "DAY RAIN INTROART"),
        ("远处看不清了", "游戏里远处被雾罩住，前景还有许多名字。你先留意什么？",
         [("确认自己一直看的那条游戏状态", "f"), ("看看这幕是怎么用颜色把远近分开的", "a")], "PC RAIN DAY"),
    ]),
    ("字幕和听感", "在真实游戏视听提示里安排注意力", [
        ("雨和脚步声", "灰蓝雨景里，你会先听还是先看？",
         [("听脚步和雨声怎么混在一起", "a"), ("先看还在屏幕上的名字和提示", "navigation_information_review")], "RAIN PATCH"),
        ("回菜单后要开新一局", "隔几天回来，想重新熟悉首关。你会怎么安排听感？",
         [("先照上次的声音开局", "t"), ("把设备总音量调低一点再进", "pace_flexible")], "MENU PATCH"),
        ("顶部一行字", "游戏上方跳出一句简中状态，你会怎样看？",
         [("先读完，再去接游戏进度", "navigation_information_review"), ("接着看主画面，熟悉的提示带一眼", "pace_flexible")], "CN PC"),
    ]),
    ("不同画面留下什么", "在实见的机位、场景和界面间取舍", [
        ("从 James 画面换过去", "左下的 James 变成 Drone 1，你第一眼会确认什么？",
         [("核对机位名称，弄清刚切到了哪儿", "navigation_information_review"), ("先看远处树线和房屋，认一下这个角度", "a")], "DAY AIR"),
        ("同一片草地另一个角度", "同一片草地在两个机位里很不一样。你会留哪张图？",
         [("留人物画面，记得刚认识的几位角色", "r"), ("留带树线和房屋的远景，看起来更开阔", "game_recording")], "DAY AIR INTROART"),
        ("亮色条挨着深地色", "晴天画面停在草地上，你还想多看一眼哪块？",
         [("前面草丛和影子叠起来的画面", "a"), ("左下两条颜色条，认一下常看的位置", "f")], "DAY"),
    ]),
    ("这一局结束以后", "失败提示后复玩或停下整理", [
        ("上方出了 Game Over", "Game Over 出来后，你接着想干什么？",
         [("重开一局，找回刚才的感觉", "t"), ("先退出这局，看看 Steam 有没有记下进度", "management_status_review")], "FIN PATCH PC"),
        ("重新找到开局状态", "刚重开，人物状态也回到开局。这回你想怎么开始？",
         [("按自己之前玩熟的方式继续", "q"), ("留一点时间，重新认一下人物名字和提示", "t")], "PATCH DAY"),
        ("下一场留到哪天", "这一局已经结束，今天还有一小会儿。你怎么选？",
         [("再进一次，想看不同光线下的游戏环境", "w"), ("先停，下次有完整时间再进", "pace_flexible")], "FIN PC INTROART"),
    ]),
    ("想看记录时怎么找", "Steam 成就与游戏累计的真实用途", [
        ("先查有没有计数", "一局结束，你想看本作的统计有没有动。你先做什么？",
         [("回 Steam 看一眼有没有记上", "management_status_review"), ("先继续玩，几局结束一起看", "q")], "FIN STAT PATCH"),
        ("成就和统计都能查", "在 Steam 里看这款游戏的资料，你比较想打开哪个？",
         [("看自己已经拿到哪些成就", "c"), ("先看自己的累计数据", "k")], "PC STAT PATCH"),
        ("还有空的成就", "看到本作还有没点亮的成就。你下一轮怎么安排？",
         [("挑一个成就当这段的小目标", "k"), ("照平时的节奏玩，再看看有没有变化", "pace_flexible")], "PC STAT"),
    ]),
    ("人物画面怎么记", "回顾参与角色和不同机位的显示", [
        ("队伍名单记忆", "回想 James 的画面，什么最容易记住？",
         [("自己的名字在左下，其他名字在右边", "navigation_information_review"), ("有几位是靠头顶的名字认出来的", "r")], "DAY"),
        ("最近与最远", "哪种机位更容易留在你印象里？",
         [("人物在画面前面，还能一眼认出名字", "r"), ("视角远一点，能同时看到树线和远处屋子", "a")], "DAY AIR"),
        ("蓝黄一道接一道", "回想这作左下的两道彩条，你最记得什么？",
         [("它们的位置好找，画面换了也能认", "f"), ("明亮的蓝和黄，跟褐色草地很不一样", "a")], "DAY AIR"),
    ]),
    ("天气留住哪些画面", "回顾晴雨的视觉、声音与静态地景", [
        ("明场与暗场", "如果两种天色都玩过，你喜欢哪个画面？",
         [("阳光下前景和远处都容易认", "navigation_information_review"), ("灰蓝天把人和树林都压成剪影", "a")], "DAY RAIN"),
        ("雨里的反光", "想起那段灰蓝雨景，你主要记得什么？",
         [("地上反光，远处是一长排树影", "a"), ("换成雨天之后，屏幕里的环境声也变了", "f")], "RAIN PATCH PC"),
        ("远处有一片屋", "远处那片白屋有什么让你印象深？",
         [("想看看这个地景在其他机位是什么样", "w"), ("记得它沿着树线露出白色轮廓", "a")], "AIR INTROART"),
    ]),
    ("后来怎么开始一局", "回看游戏起始、帮助入口和游玩选择", [
        ("更新后的入门", "如果在更新后进过入门关，哪一点觉得适合你？",
         [("有专门一段可以熟悉屏上的提示", "t"), ("从主界面自己决定先做哪一步", "pace_flexible")], "MENU"),
        ("Key Guide 的位置", "现在回想左下那行说明，你更在意什么？",
         [("自己还记得在哪，想查时能找到", "navigation_information_review"), ("知道它在那儿，就能安心多看看场景", "w")], "DAY AIR"),
        ("到主界面再进场", "后来再打开主界面，你在哪一步开始觉得顺手？",
         [("在菜单多看一会儿，先认清入口", "navigation_information_review"), ("用上一次的习惯进场，看到画面就熟了", "q")], "MENU DAY"),
    ]),
    ("游戏结果停在哪一帧", "回顾本作提示、Steam 进度与环境", [
        ("最后那行英文", "回想结尾出现英文提示的一场，什么最清楚？",
         [("能立刻知道这局已经停了", "f"), ("那会儿场景里还是有自己的角色和地景", "a")], "FIN INTROART"),
        ("过几天再进的理由", "玩过这作，还愿意再点开，通常是什么原因？",
         [("想再看不同天气里的画面效果", "a"), ("想看看自己能不能多添一个 Steam 记录", "k")], "DAY RAIN PC STAT"),
        ("已经见过的版本变化", "如果玩过更新后的游戏，什么更能让你想起这次变化？",
         [("人物名边那些以前没留意的标志", "f"), ("开时有主界面，还能单独经历入门关", "t")], "PATCH MENU DAY"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CPIONEERS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CPIONEER_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解释玩家怎么阅读菜单、画面、虚构名单、听感和结果。没有真实飞行、设备用途、攻防路线、绕过或具体操作；游戏帮助只作是否查看的选择。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="countermeasurepioneerssteam", title="反制先锋：现代无人机战场", game_ids=["steam-3379880"],
    scope="unmanedsystem 的单人 Steam App 3379880 Windows 简中本体，按已经发行的 1.2.0 界面和同 App 实机天气画面出题。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方英文 Countermeasure Pioneers: Modern Drone Battlefield。Steam 2024-12-24 UTC 发行，商店部分地区显示 23 日。2025-01-02 发布 1.2.0，新增主界面、设置、入门关。",
        "完整视频和截图核实 James、Drone 1、角色名与不同天气。没有确认任何自定义亮度、按键或音量分项，题面只使用设置入口。",
    ],
    modes=[dict(id='default', label="反制先锋：现代无人机战场 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
