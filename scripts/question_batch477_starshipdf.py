"""东方号星舰 Steam Windows 公开抢先体验专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'STARSHIPDF_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "四哥 Steam 官方：公开抢先体验与本体功能",
           "https://store.steampowered.com/app/2447090/StarShipDF/?l=schinese",
           "官方简中名与 Windows 最低需求；2026-07-20 开始销售。已完成游戏教程、舰舱多层编辑、舰载机采集和打捞、降落地表、自动化机器人以及食物、工作、建造、运输与生活。",
           "完整任务、事件、剧情和天气的初始发行文案属于后续规划。"),
    source("NEWS", "四哥 Steam 本体已发布更新",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2447090&count=20&maxlength=0",
           "官方 1848664643358413 新增地表开局、1848664643355283 已上线游戏风机和太阳能板显示会随亮度变化、1849827110430365 外挂装饰、1850460852994543 界面升级完成。",
           "只用发布版本说明，不引用安全软件提示或未实装开发项。"),
    source("SHIP", "开发者录制实际存档：四层船与两类工人",
           "https://www.gcores.com/videos/221219",
           "玩家存档中四层星舰着陆，殖民者和机器人可各自安排工作，游戏提供物资、用水、氧气和电力系统。",
           "存档人数和层数不是所有玩家开局状态。", "firsthand"),
    source("DEV", "开发者项目记：移动基地、舷窗和地表",
           "https://www.gcores.com/articles/220438",
           "作者讲到已玩的多层分舱、观察窗、舰内安排以及降落采矿，并有外星种植场景。",
           "只据已实装或实录的元素；文章中的后续计划及天气设想未作为体验。", "firsthand"),
    source("DECOR", "开发者录制的玩家星舰配件存档",
           "https://www.gcores.com/videos/222657",
           "开发者用真正玩家存档展示新增十多个外挂装饰件及由此形成的外形。",
           "外挂为游戏提供的船面零件。", "firsthand"),
    source("GROW", "开发者实录：有山有水的外星种植",
           "https://www.gcores.com/videos/219117",
           "开发者在已公开版本录制落地，在有山水的地表种植。",
           "只用地表种植和画面，不据视频标题推断所有土壤或气候。", "firsthand"),
    source("GREEN", "官方截图：草木湖区星舰",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2447090/bd5b762a839aac843082ece5ceee0b582b39cabb/ss_bd5b762a839aac843082ece5ceee0b582b39cabb.1920x1080.jpg?t=1795398048",
           "横跨弯曲湖面的草地，见岸边植被与舰内多间房。",
           "四哥发布在相同 Steam 产品页的公开 EA 画面。"),
    source("CANTEEN", "官方截图：冰原旁餐厅",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2447090/e6d3d319dcc65d967f2ca966a1d3a3649cc78a54/ss_e6d3d319dcc65d967f2ca966a1d3a3649cc78a54.1920x1080.jpg?t=1795398048",
           "蓝冷色地表，舰边餐厅里有餐桌、排座、沙发与绿植。",
           "四哥发布在相同 Steam 产品页的公开 EA 画面。"),
    source("ORBIT", "官方截图：轨道上的多层星舰",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2447090/f5167d12729079cc8c658763fe6580fd8339c81c/ss_f5167d12729079cc8c658763fe6580fd8339c81c.1920x1080.jpg?t=1795398048",
           "星空俯视可见整艘舰形、多个半开放层，界面顶栏含资源与时间，左侧暂停和右侧各类游戏状态。",
           "四哥发布在相同 Steam 产品页的公开 EA 画面。"),
    source("LAVA", "官方截图：熔岩地表与舰内切面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2447090/18c5d5d019f10e9d3d37bc1fedfef642d8709c3f/ss_18c5d5d019f10e9d3d37bc1fedfef642d8709c3f.1920x1080.jpg?t=1795398048",
           "游戏暂停，底部多种图标与栏位，外部熔岩和舱内桌椅同屏。",
           "四哥发布在相同 Steam 产品页的公开 EA 画面。"),
    source("MUSH", "官方截图：会发光的植被",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2447090/63e5ccc196d9c11286c470bb74b81d0adef0dda1/ss_63e5ccc196d9c11286c470bb74b81d0adef0dda1.1920x1080.jpg?t=1795398048",
           "有粉色发光蘑菇、绿色曲流和游戏暂停提示，旁边露出一排舱壁。",
           "四哥发布在相同 Steam 产品页的公开 EA 画面。"),
    source("PINK", "官方截图：粉色湖景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2447090/0db857dc5d2407712f45faaf43b7c3f0e5a6b25a/ss_0db857dc5d2407712f45faaf43b7c3f0e5a6b25a.1920x1080.jpg?t=1795398048",
           "湖外粉色地貌与舱内沙发、饮料设备、植物同屏。",
           "四哥发布在相同 Steam 产品页的公开 EA 画面。"),
    source("ICE", "官方截图：冰面日出",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2447090/958e7a21851cf33074d3b375ae74a3ede7dd9387/ss_958e7a21851cf33074d3b375ae74a3ede7dd9387.1920x1080.jpg?t=1795398048",
           "大片冰面与紫色母舰，地面另有独立设施和紫色晶簇。",
           "四哥发布在相同 Steam 产品页的公开 EA 画面。"),
    source("SAND", "官方截图：完工的沙漠地表",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2447090/d6d905bac3d7b88f16d47cb93d0b2dcdc2311974/ss_d6d905bac3d7b88f16d47cb93d0b2dcdc2311974.1920x1080.jpg?t=1795398048",
           "橙褐色沙漠，示范星舰由层叠紫色区块围出，标题确认地表完成。",
           "四哥发布在相同 Steam 产品页的公开 EA 画面。"),
]


GROUPS = [
    ("起手搭哪里", "区分先立生活设施、布置空间或熟悉游戏基础。", [
        ("首个舱区", "东方号有一块空舱，你打算先留给谁？",
         [("先放殖民者休息的床", "h"), ("留作给以后周转的物资间", "y")], "STORE SHIP"),
        ("第二层", "船里快摆满了，现在想怎么扩？",
         [("留相同的轮廓，往上建一层", "y"), ("沿这层边缘横着加点空间", "i")], "STORE SHIP ORBIT"),
        ("第一次开船", "刚进东方号的教学，你想先试哪部分？",
         [("按教学先搭一块能用的舱室", "t"), ("先转动视角看清现有的整艘船", "w")], "STORE SHIP ORBIT"),
    ]),
    ("东西放哪", "比较存储、人员动线与生活区的建设优先。", [
        ("餐厅和仓位", "舰上还有一间空房，缺仓位也缺桌，你先补什么？",
         [("先给物资腾间库房", "y"), ("先放张桌，让大家有地方吃饭", "h")], "STORE SHIP CANTEEN"),
        ("刚打捞完", "舰载机带回一批物资，你先看什么？",
         [("暂停看顶栏，确认什么东西补上了", "management_status_review"), ("回船舱看搬运的人都去哪里", "r")], "STORE SHIP ORBIT"),
        ("货还没收完", "船里还有没搬完的货，你的下一步是？",
         [("留到搬完再画下一个舱区", "y"), ("先把下一间房规划出来", "i")], "STORE SHIP"),
    ]),
    ("一屋两用", "区分舱室实用布置、氛围和外部观看。", [
        ("冰原餐厅", "东方号停在冰原旁，餐厅窗边空着，你怎么布置？",
         [("把几张餐桌摆到窗边", "h"), ("摆植物和矮沙发，留个看雪的地方", "a")], "CANTEEN DEV"),
        ("观察窗", "给普通休息舱留窗，你想把什么放在窗旁？",
         [("殖民者能坐下歇脚的沙发", "h"), ("一排绿植，让舱内有点颜色", "a")], "PINK CANTEEN DEV"),
        ("底层生活舱", "下层有两块空地，只够先铺一块，你挑哪边？",
         [("连着其他起居舱的空地", "y"), ("朝外能看星球那一边", "a")], "STORE ORBIT DEV"),
    ]),
    ("两类帮手", "比较游戏内分配人员、查看队伍和观察自动化。", [
        ("新机器人", "第一台机器人能用后，你先让它做什么？",
         [("留舰上看看它能分走哪些搬运", "y"), ("等降落再派它去做地表活", "w")], "STORE SHIP"),
        ("落地人手", "星舰落在植被星球，你先让谁去外头？",
         [("让机器人先出去收地表资源", "y"), ("让殖民者走出舱，自己跟着看", "r")], "STORE SHIP GREEN"),
        ("看得见的工作", "两边都有人干活，你暂停后先检查哪里？",
         [("看看舰上搬货有没有堵", "management_status_review"), ("转到舰外，看地表那批人走到哪", "r")], "SHIP ORBIT MUSH"),
    ]),
    ("舰外下一步", "区分采集、试新地点与留在当前地点。", [
        ("小行星带", "船停在小行星带，你要安排一次出勤，会选什么？",
         [("让舰载机采一趟东西回来", "y"), ("让舰载机看看能打捞到什么", "w")], "STORE"),
        ("换个星球", "在轨道忙完一趟，地面也能去，你选什么？",
         [("继续在外太空看下一处残骸", "w"), ("让整艘船落一次地面", "i")], "STORE ORBIT GREEN"),
        ("沙地落船", "东方号落在橙色沙地，你先把镜头移向哪？",
         [("先找周围能开工的地方", "y"), ("拉远一点，看紫色船体和沙地放在一起的样子", "a")], "STORE SAND"),
    ]),
    ("资源要看看", "观察看面板、完善设施与保留现有节奏的取舍。", [
        ("顶栏先看", "开局半小时，舰上开始忙了，你先停下来查什么？",
         [("顶栏还剩多少常用材料", "management_status_review"), ("镜头扫一遍，看看谁还没休息", "h")], "ORBIT STORE SHIP"),
        ("新风机", "地表更新加了风机，你会马上试吗？",
         [("建一台，看游戏电力栏怎么变", "i"), ("留用现有供电，先干另一项活", "y")], "NEWS SHIP"),
        ("餐时供给", "殖民者开始吃饭了，你接下来先顾哪头？",
         [("扫一下货物栏，看看库存够不够", "management_status_review"), ("调整桌椅，给舰里腾点吃饭的地方", "h")], "STORE ORBIT CANTEEN"),
    ]),
    ("出门还是多待", "比较改变星舰去向和继续发展现有基地。", [
        ("地表种植", "船一落在有湖的地方，你想如何安排这一站？",
         [("停久一点，试着在地面开块种植区", "g"), ("看看湖岸就出发，去下一个地方", "w")], "DEV GROW GREEN"),
        ("进下一片太空", "船刚从地表离开，你接着做什么？",
         [("补整内舱，把基地先弄利索", "y"), ("继续飞，找一处没停过的地方", "w")], "STORE SHIP"),
        ("这一趟还值不值", "在常待的星球把这一批物资收完，你会？",
         [("留这一站，多做一点基础建设", "y"), ("开始看星系里下一个落脚点", "w")], "STORE DEV SHIP"),
    ]),
    ("外壳怎么长", "观察先看完整外形，或继续把内部功能做齐。", [
        ("普通外壳", "舰体刚扩了一块，你会马上花时间看哪面？",
         [("拉远看外壳有没有变得好看", "a"), ("切回舱内，看看能放几间房", "y")], "STORE ORBIT"),
        ("换个轮廓", "外挂装饰出了新零件，你先拿它做什么？",
         [("在舰头试试新轮廓", "a"), ("先保持舰头样子，把舱室建完", "y")], "NEWS DECOR"),
        ("暂停看熔岩", "熔岩地表的舱外发红，暂停后你先做什么？",
         [("拉镜头，看看舱内外一起是什么样", "a"), ("停在原处想想空着的几块甲板怎么用", "y")], "LAVA SHIP"),
    ]),
    ("知道自己玩顺了", "对比学来的办法、自己试出变化与偏好。", [
        ("教学结束", "回想教程之后第一次独立搭舱，哪点更有成就感？",
         [("终于能把一间舱室顺手搭完", "t"), ("已经有自己的布局，和教学里的不一样", "i")], "STORE SHIP"),
        ("货物走起来", "看见舰上搬运开始跑起来，你最喜欢哪点？",
         [("几间舱的工作终于接到了一起", "y"), ("能省下时间去做自己想试的事", "pace_flexible")], "STORE SHIP"),
        ("太阳能观察", "试过新版太阳能板之后，你还记得什么？",
         [("看着光变化时，面板数字也在变", "management_status_review"), ("想再试试不同地点会有什么不同", "i")], "NEWS"),
    ]),
    ("还记得哪一站", "比较记住景色、殖民者日常与设施变化。", [
        ("藏在冰里的紫色", "看过有紫色晶簇的冰地，你最记得哪里？",
         [("镜头拉开时的冰面和日出", "a"), ("船落地后还能在旁边安排工作", "y")], "ICE SHIP STORE"),
        ("粉色窗外", "在粉湖旁停过船，回想时先想到什么？",
         [("窗外整片湖的颜色", "a"), ("舱里有人坐下歇了一会儿", "h")], "PINK STORE"),
        ("第一次整舰落地", "第一次把整艘东方号放到地面，哪点最难忘？",
         [("船从星空到了一个能看见地貌的地方", "w"), ("原来整套舱房和住的人能一起搬", "r")], "STORE SHIP GREEN"),
    ]),
    ("会留下什么", "观察最想记下或展示的舰内、舰外体验。", [
        ("初舰合影", "初舰总算搭成，你想留哪一张画面？",
         [("整艘船停在星空里的样子", "game_recording"), ("舱室开始工作、有人来回走动的样子", "r")], "ORBIT STORE SHIP"),
        ("路过发光植被", "见过发光蘑菇的地表，回想时你最想找回什么？",
         [("那些粉光在暗地里亮着的样子", "a"), ("以前停船的位置，看看还能去哪", "w")], "MUSH STORE"),
        ("餐厅最好的一刻", "看过餐厅开始有人用，你最记得哪一刻？",
         [("各桌布置完，舰里终于有个吃饭的地方", "h"), ("从窗内能同时看见餐桌和异星地表", "a")], "CANTEEN DEV"),
    ]),
    ("为什么再开", "比较重开开局、探索、造舰和继续照管。", [
        ("还有一小会儿", "关掉东方号后还会惦记它时，你想到的多半是什么？",
         [("下一间舱想留给舰里的人做什么", "h"), ("下次想换一颗什么样的星球停", "w")], "STORE SHIP"),
        ("第二艘新船", "回看自己搭过的两艘船，什么差别最值得重做？",
         [("内部各层怎么分工", "y"), ("同样的功能能不能捏出不同的外壳", "i")], "SHIP DECOR ORBIT"),
        ("另一种起点", "有了新的地表开局后，什么让你想从头试一次？",
         [("想看看没见过的那片地表", "w"), ("试能不能把最早的布局排得更顺", "y")], "NEWS SHIP ORBIT"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'STARSHIPDFS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'STARSHIPDF_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里记录在东方号上你愿意花时间的布置、经营和探索。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="starshipdfsteam", title="东方号星舰", game_ids=["steam-2447090"],
    scope="2026年7月20日开始公开发售的 Steam Windows 抢先体验，核对至2026年12月1日，覆盖本体中的多层星舰、殖民生活、舰载活动、地表生态和已发布更新。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "简体中文主名东方号星舰，官方 English 名 StarShip-DF，Steam 购买项星舰-DF 为同一 App。",
        "气候变化、完整剧情、任务系统等 1.0 路线图不作既有玩法。版本较早或没有玩到地表扩展时，可换到初舰布置、轨道、资源栏或教程。",
        "题目模拟界面选择与玩家动机，来源中的舰队冲突与实际工程内容不用于选项。",
    ],
    modes=[dict(id='default', label="东方号星舰 · Steam Windows 抢先体验", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
