"""生化女神：末日开端 Steam 本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'BIOGOD_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《生化女神 : 末日开端》简中本体页",
           "https://store.steampowered.com/app/2806120/?l=schinese",
           "Windows 单人 EA，校园第三人称，主角追问父亲与自己的来历，虚构钥匙门和密码类谜面。",
           "2025-11-02 起的正式 EA 存档；商店长文保留旧计划，更新内容另查官方公告。"),
    source("ACCESS", "Steam 本体：可用设置与辅助选项",
           "https://store.steampowered.com/app/2806120/Bio_Goddess_Doomsday_Begins",
           "本体支持设置难度、字幕、镜头舒适度、各项音量；Steam 官方英文正名。",
           "按 PC 界面实际可开启的项目，不许诺特定难度名。"),
    source("JUL", "Z School 开发组 EA1.7 已公开版公告",
           "https://store.steampowered.com/news/posts/?enddate=1783594535&feed=steam_community_announcements",
           "2026-07-09 EA1.7 已推出新校园、水道、地下室、列车等图，新游戏＋、新结局、存档槽及外观眼镜设置。",
           "只采用公开已可玩内容；不要求二周目、新地图全部体验或结局路线。"),
    source("NEWS", "Steam《生化女神》开发组历次公告",
           "https://steamcommunity.com/app/2806120/allnews/",
           "1.7.1 用 Gamma 调亮度；1.7.4 摄影测试入口加在菜单；1.7.5 二楼暗房的地图提示提早；1.7.6 标题界面和过场语音有修复；同页 1.7.8v。",
           "摄影是公开测试功能，有常规替换；不采用生存战斗测试。"),
    source("SAVEP", "Steam 本体玩家实际使用记录",
           "https://steamcommunity.com/app/2806120/",
           "拥有者描述用游戏地图寻找 PC 存档点、库存和提示/地图页面，和官方存档点实机相符。",
           "只采用玩家亲历界面存在的事实，文中其他内容不入题。", "firsthand"),
    source("SAVE", "官方画面：台灯和电脑存档点",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2806120/ss_5e68e6c65b325419d7091d60c0b18e217ff9d81d.1920x1080.jpg?t=1769518913",
           "方砖室内、老式显示器、台灯，明确有储存点信息与左上提示。",
           "Steam Windows 本体实机，只用明确可见的场景道具和 UI。"),
    source("CORR", "官方画面：幽暗走廊",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2806120/ss_9ba58c1f021546a75e6913435f8ed8b5c3f8d3e9.1920x1080.jpg?t=1769518913",
           "灰蓝色灯光和连贯走廊，可见左上提示及门形线条。",
           "Steam Windows 本体实机，只用明确可见的场景道具和 UI。"),
    source("ROOM", "官方画面：蓝色机柜室",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2806120/ss_46ba62dfb9e8245af71dc4447287d13e2a268f69.1920x1080.jpg?t=1769518913",
           "蓝色长灯、并排的设备机柜与幽深横向过道；只本地虚构场景，不问访问设备。",
           "Steam Windows 本体实机，只用明确可见的场景道具和 UI。"),
]


GROUPS = [
    ("校园开头", "故事、探路和界面偏好出门前就能体现", [
        ("学校里醒来", "校园序章刚进来，你最想先弄明白什么？",
         [("主角为什么在这里", "s"), ("自己附近能走到哪儿", "w")], "PC"),
        ("过场和寻找", "开场刚交代了主角的情况，你会？",
         [("把这段对白跟完", "s"), ("想快点自己逛一逛校园", "w")], "PC JUL"),
        ("灰蓝门框", "进灰蓝走廊，门边和左上提示都能看。",
         [("先认前面的门和墙", "navigation_information_review"), ("先读清提示再走", "q")], "CORR"),
    ]),
    ("用什么想谜面", "限制为门与虚构剧情解谜，不写破解工具或答案", [
        ("学校门钥匙", "校园里见到一扇要钥匙的门。",
         [("先看背包有没对应钥匙", "p"), ("记住门口，先看其他房间", "w")], "PC SAVEP"),
        ("界面要填密码", "碰见游戏里的密码谜面，你先做什么？",
         [("仔细读清这道题给的线索", "p"), ("看看附近还有哪些能互动", "w")], "PC"),
        ("二楼暗房提示", "地图提示提到了二楼暗房，你会？",
         [("顺路去看看暗房", "q"), ("先把眼前这间房看完", "pace_flexible")], "NEWS"),
    ]),
    ("存档附近", "具体用 PC 与可见光景做停留或先做的决定", [
        ("旧电脑出现", "看见台灯下那台旧电脑，你先做什么？",
         [("在这里先存一下", "game_recording"), ("等这段路线弄清楚再来存", "q")], "SAVE SAVEP"),
        ("多一个档位", "到存档页时还有一个空槽，你会？",
         [("另存一个，保留现在的进度", "game_recording"), ("沿用我一直用的存档位", "pace_flexible")], "JUL SAVE"),
        ("台灯底下", "存好档了，屏幕还在台灯旁亮着。",
         [("看一会儿这间屋子的样子", "h"), ("开地图想下一段去哪", "navigation_information_review")], "SAVE SAVEP"),
    ]),
    ("主线与身世", "回到已有交代的父亲线与主角视角", [
        ("问起父亲", "线索刚提到主角的父亲，你会？",
         [("接着找和父亲有关系的消息", "s"), ("先把当前走廊的路线认清", "w")], "PC"),
        ("追自己的来历", "故事开始提主角身世，你更想先搞清哪件事？",
         [("她以前不知道的那部分", "r"), ("父亲为什么牵进这件事", "s")], "PC"),
        ("过场告一段落", "一段校园过场放完，人物出现在走廊。",
         [("停一下，想想对白里的关系", "s"), ("打开地图定下现在要去的房间", "q")], "PC CORR SAVEP"),
    ]),
    ("新旧区域", "普通场景做主问，地图更新场景作可轮换替换", [
        ("机柜那条路", "走过并排的蓝色机柜，你的注意力在哪？",
         [("看看灯条和房间有多深", "a"), ("记住走过的过道长什么样", "w")], "ROOM"),
        ("列车图", "进过列车图，你想先留意什么？",
         [("看看车厢和校园哪里不一样", "a"), ("看地图上自己在哪一节", "navigation_information_review")], "JUL SAVEP"),
        ("水道新图", "水道地图刚能去，你这趟怎么走？",
         [("找一个还没去过的岔口", "w"), ("先沿目前目标走过去", "q")], "JUL PC"),
    ]),
    ("看清或者保住氛围", "可用设置要短、具体、都有可选理由", [
        ("蓝机柜太暗", "学校走到蓝机柜那间，你更愿意？",
         [("维持原本的冷暗色", "a"), ("调亮一点看清过道", "creative_edit_trial")], "ROOM NEWS"),
        ("字幕设置", "你想看懂父亲那段对白，会怎么设？",
         [("先把字幕调到舒服的样子", "s"), ("保持当前字幕，先听过场", "pace_flexible")], "ACCESS NEWS PC"),
        ("过场与脚步", "校园的对白和环境音同时响，你想？",
         [("把对白听清，先调各项音量", "s"), ("留着环境声，感受走廊气氛", "a")], "ACCESS CORR NEWS"),
    ]),
    ("想不想留个画面", "真实已提供摄影测试与普通场景选择", [
        ("电脑旁留影", "如果你用过摄影测试，走到台灯那间会？",
         [("开相机记下旧电脑和灯", "a"), ("不急着拍，去看下一间", "w")], "NEWS SAVE"),
        ("蓝房间构图", "想用摄影测试记蓝机柜室，你拍哪儿？",
         [("拍灯条排过去的整间屋", "a"), ("拍一排机柜的一角", "creative_edit_trial")], "NEWS ROOM"),
        ("不用相机时", "灰蓝走廊刚看到一排门，你停下来吗？",
         [("停下来多看一眼灯影", "h"), ("照着左上提示往前走", "q")], "CORR"),
    ]),
    ("临出门的选择", "已实现的地图、提示、存档做不同简单选择", [
        ("左上出现提示", "走到昏暗门边，看见左上又出了提示。",
         [("先认这条提示讲什么", "navigation_information_review"), ("先确认是哪一道门", "p")], "CORR"),
        ("库存还是地图", "刚从校园一间房出来，你想打开哪个页？",
         [("看看背包有没有多出东西", "c"), ("看看地图还有哪些没走过", "w")], "SAVEP PC"),
        ("旧电脑停一停", "电脑边能存，主线也还接得上。",
         [("存了先收工，下次接", "pace_flexible"), ("接着追一段父亲的故事", "s")], "SAVE PC"),
    ]),
    ("回想校园路线", "分别从墙、地图和已经进过的新区域读出印象", [
        ("熟门熟路", "回想校园里的门，你更记得哪样？",
         [("终于认出哪扇没去过", "w"), ("用钥匙解开的一扇", "p")], "PC"),
        ("暗房记得吗", "想起地图上二楼暗房的提示，你记得？",
         [("自己注意到提示那一下", "feedback_engine"), ("那间房在二楼的方位", "navigation_information_review")], "NEWS"),
        ("印象最深的新图", "去过列车或水道后，你记得哪类变化？",
         [("美术色调不再像校内", "a"), ("场景切过去时故事有了转折", "s")], "JUL PC"),
    ]),
    ("回想主角问了什么", "用时隔游玩留下的叙事或行动来分辨兴趣", [
        ("父亲的线", "回忆你玩过的主线，最想再看哪一段？",
         [("父亲的事第一次被提起", "s"), ("主角明白自己来历的线索", "r")], "PC"),
        ("序章一瞬", "想起校园序章，你记得最清楚的是？",
         [("刚开始担心主角会遇到什么", "r"), ("刚开始好奇学校布置", "w")], "PC"),
        ("重开过的故事", "玩过新游戏＋后，你最想比较什么？",
         [("哪些故事细节第一次漏看", "s"), ("自己有没有开出另一个结局", "c")], "JUL PC"),
    ]),
    ("回想游戏的光", "让氛围、观察和动机绑定到有区分的实景", [
        ("台灯记忆", "想起存档电脑，你脑里先浮出什么？",
         [("台灯照出来那一点暖光", "a"), ("那次存下的故事进度", "game_recording")], "SAVE"),
        ("设备房记忆", "想起蓝机柜室，你先记起哪一处？",
         [("顶上拉得很长的灯条", "a"), ("穿过设备间的那条过道", "w")], "ROOM"),
        ("走廊记忆", "想起那段灰蓝走廊，你还记得？",
         [("转身时门框的轮廓", "a"), ("左上提醒我接下来干什么", "q")], "CORR"),
    ]),
    ("回想怎么继续玩", "从自选的步调和进度记忆提取体验", [
        ("存下后安心", "到电脑存完就关游戏那次，你在意的是？",
         [("有个过两天能接上的位置", "game_recording"), ("今天停在故事刚好的地方", "s")], "SAVE PC"),
        ("卡在谜面", "回想在密码谜面卡了一会儿，有意思的是？",
         [("弄懂谜面里的字终于对上", "p"), ("去别处转一圈发现新房间", "w")], "PC"),
        ("画面变亮之后", "调过亮度那次，你更关心？",
         [("走廊和楼里的东西看清了", "feedback_engine"), ("亮了以后还有没有原来的味道", "a")], "NEWS CORR"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BIOGODS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'BIOGOD_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="所有题用虚构校园叙事和游戏界面，选择只描述本作游玩偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="biogoddessdoomsdaybeginssteam", title="生化女神：末日开端", game_ids=["steam-2806120"],
    scope="公开的 Steam Windows 单人 EA 本体，含有出处的故事、校园谜面、房间与存档、可选摄影功能",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Z School Studio 的 Windows 抢先体验本体，于 2025-11-02 公开，2026-11-23 官方列 1.7.8v；排除独立 Demo。",
        "Steam 简中标题原标点为《生化女神 : 末日开端》，访客展示采用常用中文全角标点；英文 Bio Goddess : Doomsday Begins。",
        "旧商店页仍保留路线图描述；1.7 及其后已公开的新地图、续档与摄影测试只按开发组实际公告。本包只写普通剧情、校园和游戏 UI，不写现实生化、武器、暴力或成人内容。",
    ],
    modes=[dict(id='default', label="生化女神：末日开端 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
