"""Seafarer: The Ship Simulator, native Windows public Steam build.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SFARE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("steam", "Steam 简中商店｜海员人生：行船模拟",
           "https://store.steampowered.com/app/2582140/?l=schinese",
           "产品 App、Windows、正式与抢先体验各自日期、简中标题及单人本体。",
           "Voyager Pack 和原声附加内容单列。"),
    source("home", "astragon 官网｜Game Info、Features、FAQ",
           "https://www.seafarergame.com/",
           "北欧风开放世界、船型、游戏内日夜和动态天气、编辑器、任务种类和 Teddy 故事。",
           "仅采公开发行版，动态天气不是现实建议。"),
    source("changes", "astragon 官网｜Updates",
           "https://www.seafarergame.com/changelog.php",
           "2025 年 LNG & Bulk 新船，2026-02 救援和船舶编辑器，04 沉浸、06 职业、08 班次任务及港口日历，10 相应正式更新。",
           "分清各节时间。忽略仅修复预告或已被后续更新替代的早期机制。"),
    source("release", "astragon 官网｜Full Release Update 24.09.2026",
           "https://www.seafarergame.com/changelog.php",
           "24.09 正式版节中的八项任务、剧情存档通关后快速游玩、单人确认，港口与声望条件。",
           "仅三项特别任务和全部战役符合重玩，不扩展为全部新任务。"),
    source("update", "astragon Steam 公告｜Patch 1.2 is now live on the Default Branch",
           "https://steamcommunity.com/app/2582140/allnews/",
           "11 月 24 日默认分支，沙盒、六存档、可分开接货运阶段、任务简报、桥楼天气显示、第三人称、船型差异航迹及成绩页。",
           "只采名为 Patch 1.2 is now live on the Default Branch 的公开更新，不用 1.3 公测。"),
    source("video", "astragon 官方｜正式版开发者直播",
           "https://www.youtube.com/watch?v=4O5iibb7ryw",
           "正式 PC 发布和原生游戏内进港地图、甲板和船桥等实机视觉场景。",
           "只用已演示的游戏场景。", "firsthand"),
]


GROUPS = [
    ("下一趟去哪", "用港口、委托和看海分辨想做的第一件事", [
        ("港口委托单", "港口委托单上有箱货和巡逻。今晚只够玩一趟，你接哪个？",
         [("接箱货，想把东西从一个港送到另一个港", "q"), ("接巡逻，想换种活做", "t")], "home"),
        ("埃迪配送", "在 Mettington 看到埃迪的配送单。你准备怎么安排？",
         [("先送这一单，给今晚定个目标", "q"), ("留到下回，先在周边看看", "w")], "release"),
        ("港口没开", "海图上一个想去的港口还锁着。你会先做什么？",
         [("看需要多少声望，再决定怎么攒", "g"), ("先去另一个开着的港看看", "w")], "changes"),
    ]),
    ("一次班只做一部分", "比较分配时间、挑任务和留进度", [
        ("货运班次勾选", "箱货委托能分开接装货、航行和卸货。剩半小时，你选哪段？",
         [("只做装货或卸货，玩一段码头班次", "pace_flexible"), ("只选航行，沿途看看港湾", "w")], "update"),
        ("班次结果看哪里", "刚交完一趟货，结算页同时有处理的货量和港口声望。你先看什么？",
         [("先看自己实际处理了多少货", "f"), ("先看离下一档声望还有多少", "g")], "update"),
        ("自由贸易留存档", "在自由贸易里，货只处理了一半，时间也不多了。你会怎么做？",
         [("存下当前进度，下次接着做", "pace_flexible"), ("把手头这单处理完再下线", "q")], "update"),
    ]),
    ("停在港里看地图", "港口选择中的路线与安排", [
        ("港口地图和日历", "今晚在港里想接活。你先翻港口日历，还是打开海图？",
         [("翻日历，看看接下来哪天有单", "y"), ("看海图，挑个还没去过的地方", "w")], "changes"),
        ("快到过的港口", "游戏开放了港口间快速旅行。没在做委托时，你会怎么用它？",
         [("跳到另一个港口，把时间花在那边的事情上", "q"), ("照样慢慢过去，想看看路上的风景", "h")], "changes"),
        ("夜里港口窗灯", "路过一排亮灯的码头窗户，你手上还没接活。接下来呢？",
         [("在这儿多看一会儿", "h"), ("打开委托列表，看看还有什么可做", "q")], "home"),
    ]),
    ("船队里换一艘", "比较是否试新船、按外观选船或用功能入口", [
        ("Big Trip 和 Willy", "港口里 Big Trip 和 Willy 都有单。你想接哪一艘的？",
         [("Big Trip，想走一趟集装箱任务", "q"), ("Willy，想看看散货任务怎么安排", "t")], "changes"),
        ("船队看货种", "新船能装什么，船队页已经列出来了。你会先看哪儿？",
         [("用货种筛自己要接的委托", "systems_builder"), ("先看看哪艘船的外形最喜欢", "a")], "update"),
        ("船舱还是甲板", "第一次上 Nordic Duchess，暂时还没领活。你先逛哪里？",
         [("先看看这艘船里面长什么样", "w"), ("先到船外的甲板，从那儿看港口", "h")], "video"),
    ]),
    ("船名、船色和旗", "比较身份感、编辑与原样体验", [
        ("新船先命名", "船只编辑器给新船留了名字和颜色。你会先改哪个？",
         [("先起名字，感觉它才像自己的船", "r"), ("先换颜色，远看也认得出来", "a")], "home"),
        ("船旗搭旧船", "给玩了很久的船挑旗子，你会怎么配？",
         [("选跟已有的船身样式最搭的", "a"), ("换个新颜色组合，看看整艘船会变成什么样", "i")], "home"),
        ("新船亮相", "买下新船时会有一段镜头带你看它。镜头结束后，你想做什么？",
         [("多看看新船的样子再开始", "a"), ("直接接一单，看看新船玩起来怎样", "t")], "changes"),
    ]),
    ("剧情一路往前或回头", "比较剧情、支线和回看的取舍", [
        ("从 Crescentport 开始", "从 Crescentport 做完战役第一章，你会接着做什么？",
         [("继续跟 Teddy 的故事走", "s"), ("先看看这个港口有哪些普通委托", "q")], "release"),
        ("快速游玩回放", "一段已经打完的战役任务在快速游玩里出现。你会重玩吗？",
         [("会，有一段对白还想听一遍", "s"), ("先把档里没做完的下一章打完", "q")], "release"),
        ("斯泰塔赫灯光任务", "Stettach 出现了新的灯光任务 A Light on the Horizon。你会怎么选？",
         [("接下来，想看看港口故事说的是什么", "s"), ("继续自己的海上行程，留着下次接", "w")], "release"),
    ]),
    ("怎么开这一局", "比较游戏保存、镜头和任务阶段的习惯", [
        ("第二个生涯存档", "已有标准生涯，菜单又空出一个新档位。你会怎么用？",
         [("另开沙盒，先去还没逛过的港", "w"), ("继续标准生涯，享受一个个港解锁", "g")], "update"),
        ("船桥和第三人称", "船已经在港里停好。你想用哪个视角多待一会儿？",
         [("留在船桥里，看看仪表和窗外", "r"), ("切到第三人称，看整艘船停在港里的样子", "a")], "update"),
        ("船桥天气屏", "支持显示天气的船上，预报提示之后会下雨。还没接活，你想做什么？",
         [("过会儿看看下雨时的海面和船窗", "h"), ("现在看委托，挑一项接着玩", "q")], "update"),
    ]),
    ("支线和游戏内记录", "比较突发任务、新目标和任务安排", [
        ("途中海豹支线", "海上出现了海豹主题的支线提示，你手上还没接活。要过去吗？",
         [("去看看，没在港口见过这项任务", "w"), ("先照自己的安排去下一个港", "pace_flexible")], "release"),
        ("港口最新声望奖励", "Crescentport 声望满级，港口有了 Flying Dutchman。开档后先玩什么？",
         [("点开这条委托，终于能看看它的内容了", "q"), ("去另一个还有声望进度的港口", "g")], "release"),
        ("日常挑战与生涯进度", "日常挑战和自己的长期生涯目标都在眼前。你今天先做哪个？",
         [("挑个当天挑战，临时换点玩法", "t"), ("看进度页，把正在做的那项接下去", "y")], "changes"),
    ]),
    ("在海上记住什么", "回顾船和景色塑造的个人记忆", [
        ("第一次在夜里进港", "回想第一次游戏里夜晚回港，哪样最容易想起来？",
         [("船窗外一排排港口灯", "a"), ("跑完这一趟后，可以按自己节奏慢下来的感觉", "h")], "home"),
        ("轻船和货轮的航迹", "看过小船和大货轮的尾迹后，你最记得什么？",
         [("两种船在水面留下的纹路不同", "a"), ("换一艘船，整局玩的节奏都变了", "pace_flexible")], "update"),
        ("雨声和脚步声", "一场雨从海上跟进港口。那趟最让你记住的是哪种声音？",
         [("一直落在船窗周围的雨声", "h"), ("从甲板走进船里时自己的脚步声", "r")], "changes"),
    ]),
    ("熟一个港的感觉", "回想班次、声望和选委托", [
        ("熟悉的港口", "同一个港口来过好多趟后，哪件事让你最愿意回来？",
         [("灯、码头和窗子越来越眼熟", "h"), ("声望高了，终于能看新委托", "g")], "home"),
        ("自己的货运档案", "翻过货运班次结果后，你更在意哪种变化？",
         [("同一类任务做得比最开始顺了", "f"), ("已经做过的活种类越来越多", "c")], "update"),
        ("第一次见到新船特写", "回想新船亮相那段镜头，你最容易记起什么？",
         [("它进镜头时的轮廓和配色", "a"), ("终于从开过的小船换到另一个船型", "g")], "changes"),
    ]),
    ("船员和角色故事", "回想角色、一起玩和独处的感觉", [
        ("Teddy 的战役", "回想 Teddy 那条主线，你更惦记什么？",
         [("他过去的事怎样影响眼前的人", "s"), ("自己一路换港、认识新地方的感觉", "w")], "home"),
        ("曾经和朋友同船", "以前跟朋友在同一艘船上接过活的话，哪点最有趣？",
         [("几个人各忙不同的事，却接得上", "o"), ("方便跟朋友一起逛同一个港口", "w")], "home"),
        ("最后一章之后", "打完 Teddy 的最后一章，哪件事让你觉得这一趟值得？",
         [("一路追的故事总算收住了", "s"), ("回头想想，已经见过许多以前没到的港", "w")], "changes"),
    ]),
    ("什么会让你再打开游戏", "回顾复玩原因中的自由、回忆与改装", [
        ("挑一趟重玩", "如果回快速游玩挑一项已经过关的任务，你更可能选哪种？",
         [("喜欢那段剧情，想回去再看", "s"), ("上次不熟，想试一次玩得更顺", "f")], "release"),
        ("沙盒档玩到后来", "玩过沙盒档后，你最想为哪件事回来？",
         [("去自己还没停过的普通港口", "w"), ("留在熟悉的港，挑想做的活", "h")], "update"),
        ("名字留在船上", "再看到那艘自己改过名字的船，最让你想继续玩的是什么？",
         [("还想给船配新的颜色和标志", "a"), ("想让这艘船在生涯里再多跑几趟", "g")], "home"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SFARES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SFARE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="题目仅用游戏内港口、仓位菜单、屏幕显示、剧情、船型外观和音效，不涉及真实航行、装货、救援或应急操作。单人体验覆盖全部主问题，不依赖 Voyager Pack 或联机。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="seafarersteam", title="海员人生：行船模拟", game_ids=["steam-2582140"],
    scope="astragon 的 Seafarer: The Ship Simulator，Steam Windows 本体，2026 年 9 月 24 日正式发售。采用 11 月 24 日默认分支已实装内容，最新版本相关设计标明解锁或可选。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 简体中文商店标题为《海员人生：行船模拟》，同一商店的购买区还曾显示《海员：船舶模拟器》。",
        "官方官网变更日志显示正式版与 1.1，而 Steam 官方公告单独确认 2026 年 11 月 24 日默认分支 1.2；12 月 1 日的 1.3 是公开测试分支。",
        "题面各港口、船名与任务按已核对的英文专名原样保留，不推定简中游戏内具体译法。",
    ],
    modes=[dict(id='default', label="海员人生：行船模拟 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
