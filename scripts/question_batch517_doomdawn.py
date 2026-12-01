"""末日黎明 DOOM Dawn 的 Steam 独立本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DDWN_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Steam 简中店铺 · 末日黎明本体",
           "https://store.steampowered.com/app/3959110/DOOM_Dawn/?l=schinese",
           "Aeon 2025 Windows 单人；简中；怪物潮持续到结束，随机道具包和魔法，火龙卷、陨落魔法、电流魔法阵。",
           "不从随机掉落推定出现概率、具体获取顺序或存档。"),
    source("itch", "AeonGame 发行页 · 回合倒计时",
           "https://aeongame.itch.io/doom-dawn",
           "开发者确认 Windows 版本同一套第一人称画面、随机道具和坚持到倒计时结束才赢。六张图中五张和 Steam 画面可配对。",
           "只用于确认倒计时与画面细节，不固定 HUD 位置、倒计时时长和发行版之间不同的功能。"),
    source("ach", "Steam 官方 Champion 成就",
           "https://steamcommunity.com/achievements/3959110",
           "本体公开唯一成就 Champion，原描述 Challenge Success。",
           "不从公开完成率推导玩家能力，不假设其它分数、任意数值条件或额外成就。"),
    source("clip", "Steam 官方 15 秒实机先行预告",
           "https://store.steampowered.com/app/3959110/DOOM_DAWN/",
           "0–3 秒黄色散光与高大剪影；3–8 秒绿色发光球由远到近；9–15 秒黄紫光交替和暗色远景。",
           "用于确认具体现象，不从剪辑顺序推定进度、技能排列或游戏定义。"),
    source("capture", "Steam 客户端帮助 · 游戏截图",
           "https://help.steampowered.com/en/faqs/view/3978-072C-18DF-FBF9",
           "启用截图功能时可以保留本体实机画面。",
           "可选的客户端功能，不假设本体自带拍照模式。"),
    source("sparks", "官方截图 · 黄光与紫白粒子",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3959110/dc3bef86672003b4f6ecf3fc1beddef289594e98/ss_dc3bef86672003b4f6ecf3fc1beddef289594e98.1920x1080.jpg?t=1770011341",
           "同一第一人称画面里有密集黄色散光和紫白光点。",
           "仅用颜色和可见形状。"),
    source("bolt", "官方截图 · 蓝白折线",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3959110/b1e5701525c2ea3ebfb830d93b09ea24f01b8e89/ss_b1e5701525c2ea3ebfb830d93b09ea24f01b8e89.1920x1080.jpg?t=1770011341",
           "蓝白折线横过暗背景，前方有高大和较小的虚构剪影。",
           "用颜色、线条和背景识别，不猜伤害、远近或打法。"),
    source("red", "官方截图 · 红色地表的落光",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3959110/4c4ccf57febf92038954c226a571f1f3a128138f/ss_4c4ccf57febf92038954c226a571f1f3a128138f.1920x1080.jpg?t=1770011341",
           "红色地表暗景、斜列亮点、竖着落下的光和高大剪影。",
           "只用画面元素，不把每个光点都归到同一魔法。"),
    source("pink", "官方截图 · 粉色爱心",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3959110/825269359495ba3c6bc059364dc28338309b8c0c/ss_825269359495ba3c6bc059364dc28338309b8c0c.1920x1080.jpg?t=1770011341",
           "大量粉色爱心浮在暗地上。",
           "颜色和符号可见，未命名其效果或来源。"),
    source("swirl", "官方截图 · 火龙卷",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3959110/5c71f66075e3de8034122fadfa17b922d084894e/ss_5c71f66075e3de8034122fadfa17b922d084894e.1920x1080.jpg?t=1770011341",
           "亮橙色竖直火龙卷与地上同色圆圈，旁有其他光粒。",
           "只用店铺已确认的虚构魔法视觉。"),
    source("green", "官方截图 · 地平线上的绿色光团",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3959110/3ab8d94899835ad8893293d6041eab2ad1738d26/ss_3ab8d94899835ad8893293d6041eab2ad1738d26.1920x1080.jpg?t=1770011341",
           "地平线发亮，绿色圆团由近到远排开，背景大部分仍暗。",
           "不对绿色光的游戏名与效果下结论。"),
]


GROUPS = [
    ("开一局", "尚未收集特效时就能回答的开场目标。", [
        ("刚进暗地", "第一次进暗色废墟，你先顾什么？",
         [("认一认地面和远处的轮廓", "w"), ("先跟着本局倒计时的节奏玩", "q")], "store itch green"),
        ("还能再开一把", "刚开新一轮，你这次想做什么？",
         [("看看能不能多撑一会儿", "k"), ("碰到什么随机魔法就试什么", "i")], "store itch"),
        ("确认时间", "开场倒计时一开始，你会？",
         [("先记住这轮要撑多久", "navigation_information_review"), ("先熟悉眼前的画面，边玩边看", "t")], "itch store"),
    ]),
    ("随机掉落", "对本作随机物件用不用，以及什么吸引尝试。", [
        ("地上有随机包", "看见随机道具包，你会？",
         [("捡起来看这次会出什么", "w"), ("先照现在的节奏接着玩", "pace_flexible")], "store itch"),
        ("开出没见过的东西", "随机包开出个陌生道具，你想？",
         [("马上试一次，认认它的效果", "i"), ("先按原来的节奏接着玩", "t")], "store itch"),
        ("再遇随机包", "这一局已经见过随机包，又碰上一个，你会？",
         [("还想看看能不能出别的特效", "c"), ("这轮先专注把倒计时走完", "q")], "store itch"),
    ]),
    ("碰到游戏魔法", "对三种有原名的魔法做实际虚构选择。", [
        ("火龙卷到手", "这轮出了火龙卷，你更想？",
         [("试一次看橙色旋涡是怎么起来的", "i"), ("接着用自己熟悉的节奏玩", "t")], "store swirl"),
        ("陨落魔法出现", "随机出了陨落魔法，你会？",
         [("留意它落下时的样子", "a"), ("先接着玩，等下次再看清", "pace_flexible")], "store"),
        ("电流魔法阵到手", "轮到你见识电流魔法阵了，你会？",
         [("试试看蓝白线条怎么铺过去", "i"), ("优先把这轮剩下的时间撑完", "q")], "store bolt itch"),
    ]),
    ("第一人称要看哪", "在已可见的暗场、光束和怪物轮廓中选择注意点。", [
        ("暗处的大影子", "眼前先冒出一个高大的剪影，你先看？",
         [("看看它和周围小影子有什么区别", "a"), ("先认清整个画面还有什么变化", "f")], "bolt clip"),
        ("红地落光", "红色地面亮起来了，你眼睛先往哪儿？",
         [("追一下从上面落下来的光", "a"), ("看地面哪部分被照亮", "w")], "red"),
        ("绿色光团过来", "一排绿色光团越来越近，你会看？",
         [("看它们由小变大的样子", "a"), ("先找回远处暗地的轮廓", "f")], "green clip"),
    ]),
    ("到哪儿算进步", "以同一轮的实际时间目标或观察重点做取舍。", [
        ("前段想分心", "前段还有不少时间，你更愿意？",
         [("等这轮出个没见过的魔法", "i"), ("按熟悉的玩法先把本局撑住", "t")], "itch store"),
        ("时间快到了", "倒计时快到了，你更愿意？",
         [("专心把这轮打到结束", "k"), ("继续按原节奏玩，结束再确认结果", "pace_flexible")], "itch store"),
        ("突然一齐亮起", "黄紫光同时铺开，你的注意力放哪？",
         [("看两种光怎么混到一起", "a"), ("回去盯这轮还剩多久", "f")], "sparks clip itch"),
    ]),
    ("要不要留一张", "在实际可出现的画面里比较记录和继续，留一条不用截图的替换。", [
        ("粉色爱心", "粉色爱心一下冒满屏，你更想？",
         [("趁画面还在，留一张截图", "game_recording"), ("接着玩，想看看还会出现什么", "w")], "pink capture"),
        ("第一道旋涡", "第一道火龙卷卷起来，你更愿意？",
         [("给这个橙色圆圈留张图", "game_recording"), ("顺着本轮进度继续玩", "q")], "swirl capture"),
        ("远处绿色一线", "没开截图功能，看到绿色光团排开，你会？",
         [("多看一眼它把远处照成什么样", "a"), ("看完一瞬就把注意力转回这局", "pace_flexible")], "green clip itch"),
    ]),
    ("这次结束了", "失败、成功、成就三种真实结果，关注下一步。", [
        ("没等到清零", "倒计时没撑完，你会？",
         [("立刻再开一轮找游戏节奏", "t"), ("先歇一歇，等想玩再开", "pace_flexible")], "itch store"),
        ("第一次撑过", "第一次撑到倒计时结束，你打算？",
         [("趁热再开一局，试试别的魔法", "i"), ("先收手，这轮目标已经到了", "q")], "itch store"),
        ("Champion条目", "Steam 里看到唯一的 Champion 成就，你会？",
         [("再玩一轮去争取点亮它", "k"), ("接着玩自己感兴趣的魔法场面", "i")], "ach store"),
    ]),
    ("下次想找的画面", "先设置一个实际可体验的小目标。", [
        ("光效太过密", "上次光点叠到认不清，你这轮想？",
         [("特意认出哪种光最醒目", "f"), ("任由几种颜色叠着看热闹", "a")], "sparks bolt"),
        ("还没见过随机阵", "这几轮没见到电流魔法阵，你会？",
         [("再开一轮碰碰新特效", "c"), ("先把已经体验过的节奏玩熟", "t")], "store bolt"),
        ("没有彩光的早段", "还没出现大团彩光的时候，你想？",
         [("先看看废墟在暗处是什么样", "w"), ("更留意这轮时间推进得怎样", "f")], "store itch green"),
    ]),
    ("光效留下的印象", "以有画面证据的三种视觉记忆对照。", [
        ("橙色转起来", "回想火龙卷，你最先想起？",
         [("地上有一圈橙光", "a"), ("竖起来时一下看清它在转", "f")], "swirl"),
        ("粉心反差", "满屏粉色爱心，哪点留在脑子里？",
         [("暗画面里突然全是爱心，反差大", "i"), ("粉光一下就和其他特效分开了", "a")], "pink"),
        ("蓝线跨过去", "看到蓝白折线时，什么最有感觉？",
         [("暗处轮廓被蓝光勾出来", "a"), ("乱成一片时还能认出是哪种效果", "f")], "bolt"),
    ]),
    ("一轮的压力感", "用具体游戏节拍区分快速过关与等待结果。", [
        ("拖到最后", "你以前打到快结束时，为什么还想继续？",
         [("想把倒计时等到头", "q"), ("想确认自己比上次撑得更久", "k")], "itch store"),
        ("暗处的剪影", "回想暗处的怪物剪影，哪点记得最牢？",
         [("角色比远看时高大很多", "a"), ("第一人称看不到全场的紧张感", "f")], "bolt clip"),
        ("多轮随机包", "随机包里总能出不一样的东西，你喜欢？",
         [("同一局也可能看到没见过的效果", "w"), ("有空开一局试一次，不用准备很久", "pace_flexible")], "store itch"),
    ]),
    ("整局给人的画面", "分别回顾轮廓、反差、颜色变化。", [
        ("地平线上的绿球", "绿色光团一排过来，你记得清的是？",
         [("绿得很亮，和废墟完全两种颜色", "a"), ("从地平线那侧逐渐放大", "f")], "green clip"),
        ("红色天地点亮", "想起红地上那串亮点，你印象最深？",
         [("落光一道道下来的节奏", "f"), ("地表像被红光盖住了", "a")], "red"),
        ("黄紫同时散开", "黄色和紫白光同时散开，你先想起？",
         [("像烟花一样的画面", "a"), ("没猜到下一瞬又会亮哪一处", "w")], "sparks clip"),
    ]),
    ("再开一轮的理由", "从成就、风格和短局目标总结回玩动机。", [
        ("唯一一项", "看到 Champion 是唯一成就，你想再玩通常因为？",
         [("想完成这个明确目标", "k"), ("想在废墟多看几种随机魔法", "c")], "ach store"),
        ("第一人称废墟", "说起本作的第一人称，你喜欢什么？",
         [("四周暗得得自己看才知道有什么", "w"), ("魔法在眼前炸开特别近", "a")], "store clip"),
        ("剩一点空闲", "有一点空就想开《末日黎明》，通常为了？",
         [("这一轮有个明确的时间终点", "q"), ("想看看这次随机道具能做出什么画面", "i")], "store itch"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DDWNS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DDWN_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的短局目标、随机魔法、第一人称画面和游戏节奏偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="doomdawnaeonsteam", title="末日黎明", game_ids=["steam-3959110"],
    scope="Aeon / AeonGames 2025 年发行的 Steam Windows 简中单人本体《末日黎明 / DOOM Dawn》。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 和同开发者页面共同证实是短局持续到结束、随机道具和魔法；明确倒计时来自开发者发行页，不固定时长与位置。",
        "游戏机制集中，保留可见粒子、符号、颜色及第一人称视角。没有把社区标签当模式，也没有从预告里的画面猜武器名称、角色能力、HUD 按钮或设置。",
    ],
    modes=[dict(id='default', label="末日黎明 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
