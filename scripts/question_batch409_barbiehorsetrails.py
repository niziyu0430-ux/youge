"""《Barbie 马儿之旅》Steam Windows 单人正式版独立题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'BARBIEHT_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("TITLE", "Steam 简体页面 · Barbie 马儿之旅",
           "https://store.steampowered.com/app/2786660/Barbie_Horse_Trails/?l=schinese",
           "Windows 10 原生，单人，2025-10-10 发售，简体商店标题及官方称呼吉祥、坎特伯雷步道公园。",
           "游戏界面没有简体中文。"),
    source("TRAD", "Steam 繁体页面 · Barbie 馬背探險",
           "https://store.steampowered.com/app/2786660/Barbie_Horse_Trails/?l=tchinese",
           "同一 App 的台港繁中标题为《Barbie™ 馬背探險》，繁中界面和字幕，Lucky 称「幸運」。",
           "角色与地点的译名随地区文本有差异。"),
    source("PARK", "发行商帮助中心 · 单人公园探索",
           "https://intercom-help.eu/outrightgames/en/articles/686774-barbie-horse-trails-game-overview",
           "可选两位芭比，吉祥可漫步、小跑或奔驰。公园有森林、野花、营地、小屋与可解锁地点。",
           "只使用游戏内探索、游玩节奏与起始角色选择。"),
    source("STYLE", "Outright Games 上线公告 · 马匹相处与装扮",
           "https://outrightgames.com/launches/barbie-horse-trails-now-available-on-consoles-and-pc/",
           "发行公告确认官方 PC 本体，宝箱有收藏物与装扮，吉祥可装鞍、编辫、换缎带；可喂食和打理以积累羁绊。",
           "具体配件情境均只在已获得时提问。"),
    source("JOURNAL", "Steam 简体页面 · 照相与日记",
           "https://store.steampowered.com/app/2786660/Barbie_Horse_Trails/?l=schinese",
           "游戏内照片可存入日志协助任务；可拍摄动物、植物、景色，帮助朋友，挖陶瓷并寻找神秘马。",
           "不另造照片导出或复杂相机选项。"),
    source("FRIENDS", "发行商发布前介绍 · 公园人物",
           "https://outrightgames.com/announcements/barbie-horse-trails-announcement/",
           "Lady Carson、护林员 Annalise、考古学家 Dr. Potts、Ken、Teresa、Nikki、Daisy 及野生动物中心属于本作。",
           "人物可在其任务所在阶段交谈。"),
    source("OPENING", "实跑攻略 · 开局、取景与小路标",
           "https://www.speedrun.com/pt-BR/Barbie_Horse_Trails/guides/0dd6q",
           "第二至四段：父亲先给拍景任务，接着到 Annalise；有小径路标、绿蜥蜴拍摄和首处考古营地；界面支持切换追踪。",
           "只用普通地图和任务，不用速通跳步。", "firsthand"),
    source("POTTS", "实跑攻略 · 三份遗物与野马",
           "https://www.speedrun.com/pt-BR/Barbie_Horse_Trails/guides/0dd6q",
           "第四、七、十、十一段为 Potts 的发掘点和陶瓷线索，第三件之后进入银峡谷野马结尾与拍照。",
           "不泄露现实操作或用游戏速通手法。", "firsthand"),
    source("TRAILS", "实跑攻略 · 标记、湖边与日夜",
           "https://www.speedrun.com/pt-BR/Barbie_Horse_Trails/guides/0dd6q",
           "Rory 有野花小径与夕照任务，Quinn 有路标、湖边萤火虫及日间鸟类照片，地图支持已解锁路标点跳转；父亲另有找背包任务。",
           "日夜差异只在指定支线启用。", "firsthand"),
    source("DAISY", "实跑攻略 · Daisy 的公园采音",
           "https://www.speedrun.com/pt-BR/Barbie_Horse_Trails/guides/0dd6q",
           "Daisy 在野生动物中心派发三段采音任务，含瀑布、另一处景点和夜间猫头鹰声，地图会标任务交互点。",
           "不要求以固定顺序同时完成别人的任务。", "firsthand"),
    source("SIDE", "实跑攻略 · 好友的支线",
           "https://www.speedrun.com/pt-BR/Barbie_Horse_Trails/guides/0dd6q",
           "有 Ken 的送货、Nikki 的时尚照、Teresa 的贴纸邮箱、Dr. Green 的采样与分类、Stella 的夜空任务及 Letty 的营地。",
           "不声称同时触发所有支线；题面使用已接或已到达的条件。", "firsthand"),
    source("HIGHPOINT", "Steam 正式版成就条件",
           "https://steamcommunity.com/stats/2786660/achievements",
           "PC 版实际有换装点、吉祥夸奖、相机教程、赛跑第一、银峡谷野马、公园资料、合照和好友任务这些记录。",
           "成就只用作版本与功能核实。"),
    source("MOMENTS", "通关实录与任务清单 · 赛跑至合照",
           "https://scorpioofshadows.com/post/barbie-horse-trails",
           "同版本任务流程：风景教程后开放夸奖互动，主线有赛跑，旁支赛可选，晚期有公园资料和众人合照；功能同时与 PC 成就页对照。",
           "所附实录为主机版，只用于核对已在 Steam 版证实的共通活动。", "firsthand"),
    source("PCVIDEO", "Windows 开局录屏 · 选择两位芭比、操作公园",
           "https://www.youtube.com/watch?v=_I_rq94xtnI",
           "首发 Windows 录屏，核本体开局和画面；同发行版的角色和基本探索。",
           "只与官方开局事实相互印证。", "firsthand"),
]


GROUPS = [
    ("带吉祥出去逛", "问玩家怎么选择下一段游览", [
        ("出来逛第一圈", "骑着吉祥出了马厩，你想先去哪儿？",
         [("去野花地看看", "w"), ("去护林站接园林官的活", "q")], "PARK FRIENDS PCVIDEO"),
        ("发现新营地", "营地刚解锁，你会怎么逛过去？",
         [("沿路慢慢走，看看林子", "h"), ("在地图上选已解锁的落脚点", "navigation_information_review")], "PARK TRAILS"),
        ("小屋边或湖边", "湖边和小屋都去得了，今天想去哪儿？",
         [("带吉祥绕着湖走一圈", "w"), ("先看看小屋附近还有什么", "c")], "PARK"),
    ]),
    ("相机先对哪儿", "观察玩家偏重观察、构图或做完图鉴", [
        ("安娜莉丝的绿蜥蜴", "安娜莉丝让你拍绿蜥蜴。到附近后先做什么？",
         [("按任务提示找绿蜥蜴", "q"), ("边找边看看还有哪些动物能拍", "w")], "FRIENDS OPENING JOURNAL"),
        ("湖边的第一张照片", "拍风景教程里到了湖边，你想怎么拍？",
         [("走到任务指的地点直接拍", "q"), ("在拍照区多看看，挑个喜欢的角度", "a")], "OPENING JOURNAL HIGHPOINT"),
        ("同一趟野花地", "去野花地时，花和小动物都能入镜。你先拍谁？",
         [("挑一丛喜欢的花拍下来", "a"), ("先把刚遇见的动物记进日志", "c")], "PARK JOURNAL"),
    ]),
    ("野马线索和公园差事", "问玩家如何处理两件都想推进的事", [
        ("考古点有两件事", "波茨博士在挖掘点等你，朋友的任务也还开着。先做哪个？",
         [("去找博士，继续挖陶瓷", "p"), ("切到朋友的支线，先帮个忙", "o")], "FRIENDS POTTS SIDE"),
        ("第二件陶瓷", "拿到第二件陶瓷，附近还有没走完的小路。然后呢？",
         [("先送回去，听听博士怎么说", "s"), ("带吉祥走完那段小路再回去", "w")], "POTTS TRAILS"),
        ("替爸爸找包", "找背包时路过挖掘点，你打算先做什么？",
         [("沿提示把背包找出来", "q"), ("先拐去看看挖掘点的周围", "w")], "POTTS TRAILS"),
    ]),
    ("换身衣服再出发", "区分装扮、探索和眼下任务", [
        ("新衣服和公园待办", "开宝箱拿到新衣服时，还有任务没交。先干什么？",
         [("找个换装点试一下", "a"), ("先去交任务，顺路再换", "q")], "STYLE HIGHPOINT"),
        ("吉祥的搭配", "马鞍和缎带都解锁以后，你给吉祥怎么打扮？",
         [("选一套互相搭配的颜色", "a"), ("留着熟悉的马鞍，试一条新缎带", "creative_edit_trial")], "STYLE"),
        ("妮琪的时尚照", "接了妮琪在湖边的拍照支线，你想怎么安排？",
         [("先做完她的拍照任务", "o"), ("先逛湖畔，看看有没有别的拍照点", "w")], "SIDE JOURNAL"),
    ]),
    ("出马厩前", "观察玩家如何安排吉祥互动与其他事", [
        ("马厩里的一会儿", "回到马厩，手里有苹果，你先做什么？",
         [("喂吉祥吃苹果", "h"), ("先看看要去哪一带做任务", "navigation_information_review")], "STYLE OPENING TRAILS"),
        ("学会夸吉祥", "学完风景拍照后，吉祥已经可以互动。接着呢？",
         [("停一下，夸夸吉祥", "r"), ("继续去见下一位护林员", "q")], "HIGHPOINT MOMENTS OPENING"),
        ("跑完一场回来", "赛跑后回到马厩，你想花时间做什么？",
         [("给吉祥刷刷毛", "h"), ("再跑一场，看看能不能更靠前", "k")], "STYLE HIGHPOINT MOMENTS"),
    ]),
    ("帮朋友做哪件事", "问玩家如何在实有支线中排序", [
        ("赶上夕照", "快日落了，你还接着夕阳拍照和采样。先做哪个？",
         [("去等夕阳，把照片拍下来", "a"), ("去找格林博士要的样本", "p")], "TRAILS SIDE"),
        ("湖边已到了傍晚", "到了拍萤火虫的时候，Ken 的东西也还没交。先做哪件？",
         [("停会儿，给 Quinn 拍萤火虫", "c"), ("先去找 Ken，把东西交给他", "o")], "TRAILS SIDE"),
        ("去公园哪一头", "Teresa 的贴纸任务和营地的忙都能做，先接哪头？",
         [("沿着邮筒找贴纸", "c"), ("去帮 Letty 看营地", "o")], "SIDE"),
    ]),
    ("换一项公园活动", "看玩家更愿练赛跑、补支线还是整理路线", [
        ("比赛后的时间", "赢过正式剧情赛以后，你想用下一段时间做什么？",
         [("再跑一场自由比赛", "k"), ("选条没走完的步道补几个路标", "q")], "MOMENTS TRAILS"),
        ("Daisy 的瀑布录音", "Daisy 要瀑布声，路上就是一处营地。你先停哪？",
         [("顺着水声找她要的录音点", "p"), ("先进营地看看，再去瀑布", "w")], "DAISY OPENING PARK"),
        ("路标与任务点", "小路的路标已经认全，下一个目标在公园另一头。你怎么过去？",
         [("从已开的地图路标跳过去", "pace_flexible"), ("骑着吉祥按小路走过去", "h")], "TRAILS PARK"),
    ]),
    ("给完成的事收尾", "问玩家如何选整理、反馈或继续推进", [
        ("拍好的植物照", "已经拍到格林博士要的花，还能再逛一会。接着呢？",
         [("先交植物照片，看看后续任务", "f"), ("再找点新的景物存进日志", "c")], "JOURNAL SIDE"),
        ("格林博士的叶子分类", "轮到给格林博士分叶子了，先安排什么？",
         [("把这轮叶子分完再离开", "p"), ("先接别的公园支线，回头再分", "pace_flexible")], "SIDE MOMENTS"),
        ("相册与资料", "已到整理公园资料的阶段，朋友的支线还有一条。先做什么？",
         [("先补完手上的公园资料", "y"), ("先把朋友托的事做完", "o")], "HIGHPOINT POTTS SIDE"),
    ]),
    ("最想留在日志里的画面", "回看玩家喜欢的取景与场景", [
        ("白天的坎特伯雷", "想起白天骑吉祥，你想留哪一张？",
         [("野花一大片铺开的画面", "a"), ("到新小屋前终于认出路的画面", "w")], "PARK JOURNAL"),
        ("把公园拍进去", "拍过瀑布附近和湖边后，你更想回哪儿再看一次？",
         [("去瀑布边，慢慢听水声", "h"), ("回湖边，看看水面日落变成什么颜色", "a")], "DAISY TRAILS PARK"),
        ("大合照时", "公园最后的大合照，你最舍不得哪一部分？",
         [("一路认识的人都来合照", "o"), ("大家看见公园收尾时的样子", "s")], "HIGHPOINT POTTS"),
    ]),
    ("和吉祥相处", "回看玩家偏好的陪伴、成长和比赛", [
        ("羁绊一路养上来", "吉祥的羁绊升了以后，你最喜欢哪个过程？",
         [("在马厩慢慢刷毛、喂她零食", "h"), ("把羁绊一点一点养到更高", "g")], "STYLE HIGHPOINT"),
        ("骑着自己的吉祥", "回想你后来给吉祥选的装扮，你更在意什么？",
         [("她最后有一身我认得出的搭配", "a"), ("每件配件都让我想起在哪找到的", "c")], "STYLE"),
        ("有吉祥在身边", "跟吉祥结伴以后，哪种时候最容易想再玩一会？",
         [("她陪着我走一段安静的小路", "h"), ("跑完了还想拿一次第一", "k")], "PARK HIGHPOINT"),
    ]),
    ("不同朋友的记忆", "回看玩家喜欢的关系或完成好友任务的原因", [
        ("两位芭比的开头", "第一次在两位芭比里选人，更吸引你的是什么？",
         [("跟着自己喜欢的那一位看故事", "r"), ("看看两位小小园林官要怎么帮公园", "s")], "PARK FRIENDS PCVIDEO"),
        ("帮朋友跑过的腿", "回想帮朋友做支线时，哪个环节让你愿意继续？",
         [("帮 Ken 送到以后，再跟他聊几句", "o"), ("沿着几个邮筒把贴纸逐个找齐", "c")], "SIDE"),
        ("Daisy 的采音地点", "如果帮 Daisy 录过声音，你更爱这条支线哪一段？",
         [("第一次知道公园里还有这样一个录音点", "w"), ("把各处录到的声音一点点凑齐", "c")], "DAISY"),
    ]),
    ("拼起公园的故事", "回顾玩家如何记住任务或最后一个线索", [
        ("银峡谷的野马", "找到银峡谷野马那次，你印象最深的是什么？",
         [("几件陶瓷终于串成了一条线索", "p"), ("吉祥陪着我看到那匹野马的那一刻", "r")], "POTTS HIGHPOINT"),
        ("踩过小路标", "做小路标任务时，哪个瞬间让你最有成就感？",
         [("原本陌生的小路能自己认出来了", "g"), ("沿着小路发现了没留意的公园角落", "w")], "OPENING TRAILS"),
        ("补全日志以后", "打开公园日志回看，你最想翻到什么？",
         [("把一项任务做齐的几张照片", "c"), ("看见某张照片就想起当时走的那条路", "game_recording")], "JOURNAL HIGHPOINT"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BARBIEHTS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'BARBIEHT_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="选项反映玩家在坎特伯雷这段经历更在意什么。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="barbiehorsetrailssteam", title="Barbie 马儿之旅", game_ids=["steam-2786660"],
    scope="PHL Collective 与 Outright Games 的 2025 年 Barbie Horse Trails（steam-2786660）Windows 单人正式本体。特定支线和较后章节可换成先前的公园情境。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 简体商店展示名为《Barbie™ 马儿之旅》，繁体商店展示名为《Barbie™ 馬背探險》；英文 Barbie Horse Trails。",
        "原生 Windows 版于 2025-10-10 发售。客户端支持繁体中文界面和字幕。简体仅为商店及本问卷文案。游戏中的马儿 Lucky 在两个商店页面分别叫吉祥、幸運，本题沿用简体商店叫法。",
        "任务和地点大多用中文描述，辅以游戏里的角色名，未要求任何额外内容。",
    ],
    modes=[dict(id='default', label="Barbie 马儿之旅 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
