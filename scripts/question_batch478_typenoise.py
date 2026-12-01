"""残音系少年少女 Steam Windows 正式版专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'TYPENOISE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "DankHearts 与 WhisperGames 官方 Steam Windows 产品页",
           "https://store.steampowered.com/app/2507560/TypeNOISE_Shonen_Shojo/?l=schinese",
           "错综杂音城、日常与异样东京、多分支、点击解谜、线索与遗忘的记忆，同名体验版和数字设定集另外列出。",
           "商店文案曾标初发售时无语音；后续 Steam 免费更新须按开发者新公告认定。"),
    source("OFFICIAL", "DankHearts 中文官网：系统介绍",
           "https://www.zatsuonkei.com/zh",
           "探索日本城市变形的迷宫，找杂音碎片并拼合，播放回忆后环境改变，绝对对话利用已发现的记忆。",
           "从题目所在正式关卡确认具体道具，不用官网体验版限定作为前提。"),
    source("EARLY", "MYU 官方简中指南：关卡1-2、2-2",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3565074330&l=schinese",
           "1-2 书桌咖啡杯、白板、数值面板、墙画和鱼笼、记忆回路、梯上梯下装置与井盖。2-2 棕白红眼影盘、悬挂模特、学生肩包与手帕、回忆的滋味和新鲜的体验。",
           "以下同一官方长指南按章节记录核对范围；不逐字照抄或公布具体答案。"),
    source("SING", "MYU 官方简中指南：关卡2-4",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3565074330&l=schinese",
           "卡拉OK包厢、手绘警车、蜜瓜汽水按钮、两只水杯、橙汁与乌龙茶、矮桌、平板点歌机、保育员传单和折纸等。",
           "只采编分辨饮料、物件检查、记忆回放、安全情节。"),
    source("OBJECT", "MYU 官方英文指南：第3章道具和小屋",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3508247009",
           "3-4 有画箭头的纸、桌抽屉、制服、照片、飞碟贴纸、玩具钥匙与小屋，回放一段残音后小屋可调查。",
           "物件名称按中文意思意译，不列具体谜底。"),
    source("LATE", "MYU 官方英文指南：8-2与尾章",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3508247009",
           "床边光照提示、抽屉、撕碎的日记、毕业册与学生证，缝纫包和布合成手套，存在通往真结局的额外回放；尾章搜集照片和金属碎片。",
           "这些章节只作有体验的替换，调查与取舍不公布具体关键答案。"),
    source("VOICE", "DankHearts Steam 开发者公告：Windows 全语音更新",
           "https://steamcommunity.com/app/2507560/?curator_clanid=4777282",
           "购买原 Steam 本体的玩家可从11月12日起免费更新至全语音。同帖列出演员名单。",
           "地区页面公告显示日可能相差一天，未将全语音当作初版特征。"),
]


GROUPS = [
    ("先看哪里", "区分用手边细节和按空间分块来找线索。", [
        ("圆洞书桌", "刚进圆洞，看见书桌和墙画，你先查哪边？",
         [("点书桌，看看桌上有什么", "p"), ("先看看墙上的画", "w")], "EARLY"),
        ("卡拉OK按钮", "一进包厢，你第一眼会点哪个？",
         [("手绘警车，看是谁画的", "r"), ("饮料机，先看按钮都写了什么", "p")], "SING"),
        ("带箭头的纸", "碰见桌抽屉，又找到一张箭头纸，你怎么做？",
         [("对着纸先想它要我怎么按", "p"), ("先打开抽屉机关，认一下按钮", "t")], "OBJECT"),
    ]),
    ("道具怎么用", "比较先读说明、先摆到机关边和寻找互补物件。", [
        ("带数字的面板", "圆洞的数字面板到手，你先做什么？",
         [("逐块翻说明，看看背面有什么", "p"), ("开梯子底下的装置，先看看空位", "t")], "EARLY"),
        ("眼影盘颜色", "眼影盘逐渐找齐，你怎么对付塑胶模特那题？",
         [("先回听残音里说的妆容", "r"), ("先打开调色，试试看能混出什么", "i")], "EARLY"),
        ("缝纫包", "找到缝纫包和一大块布时，你先做什么？",
         [("在道具栏试试把两件合成", "i"), ("先记好两件道具，再查房间剩下的地方", "w")], "LATE"),
    ]),
    ("残音何时播放", "比较回放了解人物还是把摸索连续做完。", [
        ("凑齐记忆回路", "圆洞集齐了「记忆回路」，你现在听吗？",
         [("马上播放，听刚捡的东西怎么连起来", "s"), ("先把身边物件再查一遍", "c")], "EARLY"),
        ("梳妆手帕", "学生包里的手帕补全了残音，你接着做什么？",
         [("先播放，听听她们聊了什么", "r"), ("走回模特那边，先看看谜面", "p")], "EARLY"),
        ("飞碟贴纸回忆", "照片和飞碟贴纸都看过了，集满时你做什么？",
         [("先听完整段回忆", "s"), ("先留意哪件道具可能还用得上", "navigation_information_review")], "OBJECT"),
    ]),
    ("手卡住了", "比较重审线索和把局部动作再试一遍。", [
        ("梯子上下", "梯下机关解了，梯上的还没动，你先做什么？",
         [("先回看下面那台给了什么", "p"), ("先点开上面的，看看要输什么", "t")], "EARLY"),
        ("包厢杯托", "桌上两个杯托，你想不起饮料怎么放，怎么办？",
         [("回听包厢里谁点了什么", "r"), ("先记住桌上杯托的位置，再查线索", "navigation_information_review")], "SING"),
        ("拼回日记", "已经找了一些日记碎片，你先做什么？",
         [("先试着拼已有的，看看缺哪些位置", "p"), ("去旁边搜余下的，再一块儿拼", "c")], "LATE"),
    ]),
    ("调查的路线", "观察先补物件、先确认出口和先理顺画面。", [
        ("白板与梯子", "圆洞里白板和梯子都能看，你先去哪边？",
         [("去白板旁边翻线索", "c"), ("先看梯子上有没有出去的路", "w")], "EARLY"),
        ("传单与折纸", "包厢附近留了传单和折纸，你会先挑哪件？",
         [("看招募传单里写了什么", "s"), ("先点折纸，看看里面有没有夹东西", "p")], "SING"),
        ("毕业册与学生证", "看到毕业册和装学生证的包，你先翻谁？",
         [("翻毕业册，看里面有谁", "r"), ("查看学生证，先对上人名", "navigation_information_review")], "LATE"),
    ]),
    ("出口到了", "比较补记忆、回顾人物和顺着剧情向前。", [
        ("圆洞的井盖", "井盖已经能出去了，你怎么安排最后一步？",
         [("先回看刚解的记忆，把人物和事件对上", "s"), ("直接从井盖出去，看看对面是哪儿", "w")], "EARLY"),
        ("模特旁的门", "模特谜题解开后门能走了，你先做什么？",
         [("走出去看下一段故事", "s"), ("再扫一眼房间，确认碎片拿齐了", "c")], "EARLY OFFICIAL"),
        ("毕业照片", "毕业册那段接近尾声，还有碎片可查，你会？",
         [("留在原处，把她没说完的事拼一下", "c"), ("先出门，让故事接下去", "s")], "LATE OFFICIAL"),
    ]),
    ("对话怎样跟上", "比较追问人物、查找来处和读完后的注意点。", [
        ("听回忆的重点", "第一次能播放残音时，你怎么跟住内容？",
         [("留意他们彼此怎么说话", "r"), ("抓一两件可能用来解谜的细节", "p")], "EARLY OFFICIAL"),
        ("对话卡在选择", "绝对对话给出几项回应，你先回想什么？",
         [("角色以前最在意什么", "r"), ("哪段已见过的残音能解释眼下这句", "p")], "OFFICIAL"),
        ("全语音更新", "玩过全语音版时，第一次遇到喜欢的角色，你怎么读？",
         [("等这句声音收尾再翻页", "a"), ("读懂字幕就翻下一句", "pace_flexible")], "VOICE OFFICIAL"),
    ]),
    ("带着什么继续", "比较记录、组装、试菜单和看道具用途。", [
        ("三个数字", "圆洞的面板数字都见过了，你习惯怎么记？",
         [("自己写一笔，把数和背面记号放一起", "game_recording"), ("直接看道具栏，需要时再翻", "navigation_information_review")], "EARLY"),
        ("桌上第二个杯子", "矮桌上的第二只杯子能点后，你先做什么？",
         [("拿走它，看看能跟第一只做什么", "c"), ("先看看点歌机有没有亮", "p")], "SING"),
        ("玩具小屋", "回放之后玩具小屋能调查了，你先做什么？",
         [("带上刚得的玩具钥匙过去", "p"), ("翻一下还没细看的照片道具", "c")], "OBJECT"),
    ]),
    ("房间记忆", "比较记得童话感、物件或解开的瞬间。", [
        ("下到圆洞", "第一次回想圆洞，你最先看见脑子里哪样东西？",
         [("那架通向井盖的梯子", "a"), ("终于能调查的鱼笼", "p")], "EARLY"),
        ("包厢余味", "离开卡拉OK包厢后，哪件事留下的印象更深？",
         [("那些饮料在回忆里是人物自己点的", "r"), ("原来杯托也是一道题", "p")], "SING"),
        ("半个玩具屋", "小屋那段过去后，你最容易想起什么？",
         [("玩具屋突然有了故事的感觉", "s"), ("看见小钥匙而后想通去处那一刻", "p")], "OBJECT"),
    ]),
    ("拼好的感觉", "比较为了情节、完成收藏和想出答案的满足。", [
        ("第一段回放", "第一段残音凑满时，哪一点更让你想继续？",
         [("这几样小物件果然拼成了一段记忆", "c"), ("播放后，房间里又有地方能查了", "p")], "EARLY OFFICIAL"),
        ("冰淇淋旧事", "回想《融化的冰淇淋》，什么更耐回味？",
         [("模特和化妆颜色的游戏设计", "a"), ("普通的小事把几个人连到一起", "s")], "EARLY"),
        ("纸片排顺", "把撕碎的日记拼顺后，哪一刻最让你停下来？",
         [("最后几片终于对上了", "p"), ("能连着读那个人没说出口的话", "s")], "LATE"),
    ]),
    ("记住他们的方式", "比较人物交流、美术和空间所留下的印象。", [
        ("奇怪的东京", "第一次看错综杂音城，你更留意什么？",
         [("眼熟的东京街景怎么变样了", "a"), ("这群失忆的人会彼此怎么介绍", "r")], "STORE OFFICIAL"),
        ("话里的线索", "回想绝对对话，你更记得哪种瞬间？",
         [("先前一句没多想的话，现在说得通了", "p"), ("那个人终于肯把想法说出来了", "r")], "OFFICIAL"),
        ("模特和彩妆", "那间房看久了，你记住的是哪一眼？",
         [("几盘颜色摆在一起的样子", "a"), ("模特和她们聊化妆那段之间的关系", "s")], "EARLY"),
    ]),
    ("再开一次", "区分补谜题、补回忆、重温和看不同分支。", [
        ("重进圆洞", "回想最早进圆洞的时候，你重玩会想先看什么？",
         [("注意没点过的小东西", "c"), ("试着自己更快想通两台装置", "t")], "EARLY"),
        ("不同结尾", "看完一个结局，什么更能让你重开？",
         [("去找漏掉的几段残音", "c"), ("看看人物做了不同选择会走到哪", "s")], "STORE LATE"),
        ("再听一遍", "重开一小段熟悉的剧情，你最想找回什么？",
         [("重新听到角色讲话时的语气", "r"), ("停在最喜欢的场景画面再看一会儿", "a")], "STORE OFFICIAL VOICE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TYPENOISES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'TYPENOISE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里记录你在错综杂音城里如何找线索、理解人物和回看故事。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="typenoiseshonenshojosteam", title="残音系少年少女", game_ids=["steam-2507560"],
    scope="Steam Windows 正式本体。以开发者攻略记录的章节和机关为准，在相关内容已体验的情况下回答。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 中文名残音系少年少女，官方英文 Type-NOISE: Shonen Shojo，日文 雑音系少年少女，攻略的简中内文亦写杂音系少年少女。",
        "初次 Steam 版 2025 年 9 月 16 日；后续赠送日文全语音所依赖内容仅作一条可替换题。无售价、DLC 内容或试用版要求。",
        "题目把游戏里的记忆碎片和机关当作谜面；选项为玩家可做的查看、调换和回访，不直接给出谜底，亦避开作品中的沉重场面细节。",
    ],
    modes=[dict(id='default', label="残音系少年少女 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
