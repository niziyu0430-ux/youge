"""Original Eleven Table Tennis Windows SteamVR questionnaire."""

from question_authoring import SIGNALS


PC_RELEASE = 'https://store.steampowered.com/news/posts/?appids=488310&enddate=1730406190&feed=steam_community_announcements'
MINIGAMES = 'https://store.steampowered.com/news/posts/?appids=488310&enddate=1613490829&feed=steam_community_announcements'
LATEST = 'https://steamcommunity.com/app/488310/allnews/'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'ETT_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam Windows SteamVR · 正式本体及简中',
           'https://store.steampowered.com/app/488310/_/?l=schinese',
           'Windows 本体需要 SteamVR；简体中文界面，核对页可见 180 篇简中评测；本体可同 AI 比赛。',
           '保留官方名，中文说明“VR 乒乓球”；和 Quest 商店原生版分别核实。', 'official_store'),
    source('MODES', 'Eleven VR 官方 · 单人、训练与小游戏', 'https://elevenvr.com/',
           '发行方列出单人游戏、训练和小游戏。',
           '只用 Steam 稳定分支可对应的功能，忽略 Quest 特有界面。', 'official_product'),
    source('AI', '正式 Steam 重制补丁 · 单人难度和自由对打', MINIGAMES,
           '正式发布把 AI 难度换为可调滑块，并加入少失误模式。',
           '题面只问游戏内 AI 开关，不依赖难度数值或实际乒乓训练。'),
    source('FREEHIT', '开发者 Steam 公告 · 自由对打 AI',
           'https://store.steampowered.com/news/posts/?appgroupname=Eleven%3A+Table+Tennis+VR&appids=488310&enddate=1721994828&feed=steam_community_announcements',
           '游戏正式支持对 AI 的 Free Hit，也有单独的难度 UI。',
           '用实际显示的选项，不保证获得跨平台赛事积分。'),
    source('BALL', '开发者发布记录 · 发球机与预设名称', PC_RELEASE,
           'SteamVR 更新记录含发球机预设存储、球拍与胶皮预设的更新。',
           '仅在 PC 游戏内调用或另存既有预设，不写外部文件和硬件调校。'),
    source('LAB', '开发者正式公告 · 四区和发球机', MINIGAMES,
           '四区为公开内置小游戏，发球机可自定练习预设；旧 Targets 和 Waves 都已移除。',
           '只使用仍能确认的游戏模式及本人出现的按钮。'),
    source('WALL', '正式补丁 · 墙面模式新增球速显示', PC_RELEASE,
           '墙面小游戏已有游戏球速读数，SteamVR 同期正式发布。',
           '只讨论屏幕读数，不写现实动作建议。'),
    source('ROOMS', 'SteamVR 正式环境与当前修订', LATEST,
           '当前发布说明更新 Chalet 的反射与 Studio 台面光影，历史补丁有 Arena 环境。',
           '只针对本体虚拟场景；不引用付费换台功能。'),
    source('ARENA', '开发者 PC 公告 · Arena 和工作室', PC_RELEASE,
           'Arena 有已上线的 Stiga 台和预览图，SteamVR 构建单列。',
           '不承诺仅 Quest 或 Pico 具备的桌台外观和混合现实。'),
    source('SERVE', '正式 Steam 406.5 · 发球练习', LATEST,
           '当前 Steam 正式补丁修复 Serve Practice 里留着的菜单指针。',
           '只讨论指定练习或退出模式，不给真实发球操作。'),
    source('VIS', '正式 Steam · 球显示页、模糊和试览', LATEST,
           '球的 Visual 菜单可试览不同运动显示，并可预览 logo 强调效果。',
           '只修改 VR 游戏显示效果。'),
    source('PADDLE', '正式 SteamVR · 球拍胶皮与观战显示选项', PC_RELEASE,
           '球拍、桌台、球设置拆到新面板，官方 PC monitor 模式可显示或隐藏控制器。',
           '仅用同一电脑已开通的观众显示与本人已有预设，不使用外部镜像工具。'),
    source('SPECTATE', '开发者 PC 发布 · 旁观画面和桌面位置', MINIGAMES,
           '正式 PC 有本机观众画面；球拍位置预设可多套保存，游戏内支持桌子重新居中和教程。',
           '只调游戏虚拟场景；不问现实空间站位。'),
    source('BUILD', '已验证跨平台构建边界', 'https://steamcommunity.com/app/488310/eventcomments/',
           'Steam 对应官方 2026 年 7 月虚拟形象同步补丁，沿用其 Windows 本体更新流。',
           'Quest 原生和 Rift 条目已分开；多人、回放工具和 beta 新功能不作为获得题目条件。'),
]


GROUPS = [
    ('开局给对打还是给比赛', '依据游戏中自由对打与独立计分对局的差别行动。', [
        ('直接对 AI 打一局', '打开 Eleven，AI 自由对打和计分比赛都能玩。今天只有几分钟，你先开哪个？',
         [('自由对打，想随时收住这段游戏', 'pace_flexible'), ('计分比赛，想有一场明明白白的结果', 'f')], 'STORE MODES FREEHIT'),
        ('调 AI 难度或照常玩', '单人赛刚赢了一次。下一局你会保留原来的 AI 难度，还是调一点看看？',
         [('保留，想知道刚才的结果能不能再来一次', 't'), ('调一点，想看看跟下一档比会是什么样', 'k')], 'STORE AI'),
        ('少失误开关的选择', '自由对打设置里有少失误开关。你想打开看一段更长的对练，还是留着现在的普通模式？',
         [('打开，想把一段来回多留一会儿', 'a'), ('留普通，想看看平常 AI 回过来什么', 'i')], 'AI FREEHIT PADDLE'),
    ]),
    ('发球机只留一种练习还是试别的', '从可存的发球机预设切换训练体验。', [
        ('沿用预设或另存', '发球机里有一套常用预设。你想沿用它看今天的感觉，还是另存一套新的只试一会儿？',
         [('沿用，想知道今天和上次差在哪儿', 't'), ('另存，想给突发的想法留个位置', 'creative_edit_trial')], 'BALL LAB'),
        ('两份旧预设如何接起来', '发球机列表有两套你之前留过的练习。剩下几分钟，是把旧的一套做完，还是两套各试一会儿？',
         [('做完一套，喜欢把这段练习收完整', 'f'), ('各试一会儿，想在同一晚比较两种感觉', 'i')], 'BALL LAB'),
        ('把新预设保存到哪一份', '发球机刚试出一个想留的设置。你会给旧预设存个新版本，还是另起一个名字方便找？',
         [('存进旧的，以后仍从同一个入口开', 'pace_flexible'), ('另起名字，想分开记住前后两套', 'y')], 'BALL LAB'),
    ]),
    ('切成球墙还是四区', '每次小游戏以不同反馈和完成方式作选择。', [
        ('墙面读数和四区目标', '墙面小游戏能看球速，四区要看落在哪格。你更想把今晚最后几分钟留给谁？',
         [('墙面，想有一个直观数字可以比较', 't'), ('四区，想看看不同区域轮流出现的感觉', 'i')], 'LAB WALL'),
        ('四区打过后还想玩什么', '四区刚结束，手头还有时间。你会再玩一回看看能不能超过上次，还是切到发球练习？',
         [('再玩四区，想对照刚才自己的表现', 'k'), ('切去发球练习，今天想换一个任务', 'i')], 'LAB SERVE'),
        ('球墙不一定用来刷数字', '墙面小游戏刚出现一组速度读数。你会继续看几次数字能差多少，还是收掉墙面去跟 AI 自由打？',
         [('再看几次，把有意思的差别看清楚', 'navigation_information_review'), ('去自由打，想把单人时间留给来回对练', 'a')], 'WALL FREEHIT'),
    ]),
    ('换虚拟球室时把什么放在前面', '使用 Steam 正式环境与本人自由选择的体验。', [
        ('小屋或工作室', 'Chalet 小屋和工作室都可选。今天还想测发球机，你会回已经熟的工作室，还是带着原预设去小屋？',
         [('回工作室，尽量保留上次的对照条件', 't'), ('去小屋，想看看同一练习换个背景怎样', 'a')], 'ROOMS BALL LAB'),
        ('竞技馆和家里之前哪个', '下次 AI 单场前，环境菜单还开着。你会选场馆 Arena，还是回较安静的 Chalet？',
         [('选场馆，想有一场正式比赛的感觉', 'k'), ('回小屋，那种画面更合今天的心情', 'a')], 'ROOMS ARENA STORE'),
        ('在同一个场景继续或出去看看', '工作室光影更新之后已经玩过一次。你会再开这里把练习做全，还是从房间菜单选个没仔细看过的？',
         [('再开工作室，想把上回的练习接下去', 'f'), ('换房间，想看看别处的桌面和光线', 'i')], 'ROOMS ARENA MODES'),
    ]),
    ('预览虚拟球的时候先看哪一项', '用内置球视觉预览和已存在的画面选项作选择。', [
        ('标志和模糊效果', '球的视觉页能先看标志和动态模糊。你会留着默认开始，还是先换一点设置比较预览？',
         [('留默认，今天想把时间留给对局', 'pace_flexible'), ('先比较，想看什么显示最容易认出球', 'navigation_information_review')], 'VIS'),
        ('先测清楚球还是先换房间', '小屋里有时没看清球的标志。你会先试视觉页的标志效果，还是暂时保留设定换工作室看看？',
         [('调标志，只改一项更容易看出区别', 't'), ('换工作室，想看看和背景有没有关系', 'i')], 'VIS ROOMS'),
        ('预览画面要看什么', '打开球的视觉预览，你想先看模拟旋转速度变了画面有什么不同，还是先调整标志在预览里的显眼程度？',
         [('先看速度变化，想看看什么时候还能认出来', 'navigation_information_review'), ('先改标志，想让画面符合自己的习惯', 'creative_edit_trial')], 'VIS'),
    ]),
    ('保持球拍还是另存一套', '只通过 Steam 虚拟球拍及胶皮预设形成选择。', [
        ('原球拍和另一副胶皮', '球拍预设已经用惯了。你会在开自由对打前换一套已存的胶皮，还是保留原来那套？',
         [('换一套，想看看今天能不能感觉出差别', 'i'), ('留原来，想在相同条件下玩一段', 't')], 'PADDLE BALL FREEHIT'),
        ('两套位置预设', '球拍的两份位置预设都在菜单里。你要试一个旧档做对照，还是另存一份新预设再玩？',
         [('用旧档，想先找回已经习惯的感觉', 't'), ('另存新的，想留下今晚试出来的配置', 'creative_edit_trial')], 'PADDLE SPECTATE'),
        ('教程或设备设置页', '刚把游戏中的桌子重新居中。你会回教程复习一下这些菜单，还是直接留这个位置开单人？',
         [('重看教程，想弄清哪一处以后还能改', 'navigation_information_review'), ('直接开单人，眼下的画面已经合适', 'pace_flexible')], 'SPECTATE STORE'),
    ]),
    ('给电脑屏幕上的观众看多少', '本机旁观显示只出现在该 SteamVR 电脑上。', [
        ('旁观画面或者自己静静玩', '朋友站在电脑旁边，也想看你玩一局。你会打开本机观众画面，还是先跟 AI 试完这局再给他看？',
         [('现在打开，想让他也看看这场怎么玩', 'g'), ('先试完，想自己玩熟一次再展示', 't')], 'SPECTATE STORE'),
        ('显示控制器与否', '电脑的旁观画面已经打开。你会先显示控制器让人看懂操作，还是隐藏它们让屏幕干净一些？',
         [('显示，希望看的人明白游戏接收到什么', 'navigation_information_review'), ('隐藏，想把画面留给球桌和球拍', 'a')], 'PADDLE SPECTATE'),
        ('先展示 AI 单场还是发球机', '旁边的人第一次看 Eleven 的电脑画面。你会先给他看一场 AI 计分，还是先展示发球机的预设？',
         [('AI 计分，想让他看到完整一局怎么结束', 'f'), ('发球机，先给他看游戏里不容易猜到的玩具', 'i')], 'SPECTATE STORE BALL'),
    ]),
    ('发球练习收尾换什么', '从确认存在的 Serve Practice、AI 和训练菜单作短选择。', [
        ('发球练习后一个决定', '发球练习做完几轮，今晚最后一段想用来再练一次，还是换成 AI 双方计分？',
         [('再练一次，想把刚才忘掉的一步补回来', 't'), ('换成计分，把这晚玩成一局完整比赛', 'f')], 'SERVE STORE'),
        ('发球练习是独立模式', 'Serve Practice 已开着，菜单还能返回发球机。你想继续专心做眼前这一项，还是换一种会出球的练习？',
         [('留在这里，今天只想完成这一项', 'f'), ('换发球机，看看另一种练习会是什么节奏', 'i')], 'SERVE BALL LAB'),
        ('环境更新和一次练习', '在小屋刚打完自由对练。今天最后想看的是新光线下的球，还是发球练习做完后的感觉？',
         [('留小屋，想把刚看到的画面多留一会儿', 'a'), ('去发球练习，想有一个具体的收尾', 'f')], 'ROOMS FREEHIT SERVE VIS'),
    ]),
    ('最先回想起哪个房间', '只回顾已经玩过的虚拟球室。', [
        ('环境和玩法留下谁', '竞技馆和工作室都玩过。最想重开的是画面新鲜的那间，还是自己最熟的那张球台？',
         [('画面新鲜的，回去还想看看几个角落', 'i'), ('最熟的，马上就记得怎么玩过', 't')], 'ROOMS ARENA'),
        ('小屋安静和得分时刻', '你在 Chalet 打过一局记得很牢的比赛。现在先想起来的是小屋的气氛，还是最后几分？',
         [('小屋的气氛，摘下头显之后还记得那张桌子', 'a'), ('最后几分，回想时先数的是比分变化', 'k')], 'ROOMS STORE'),
        ('看过同一个球室的两种画面', '有一次你自己戴头显玩，也看过同个房间的本机旁观画面。现在更想让朋友看到哪一个？',
         [('头显视角，最能说明我为什么喜欢那个房间', 'a'), ('旁观画面，别人更容易和我一起看到来回', 'g')], 'ROOMS SPECTATE'),
    ]),
    ('单人对练留下什么', '回顾本人实际玩过的 AI 或训练选项。', [
        ('自由打和计分先从何讲起', '你先自由对打，后来才认真打 AI 计分。现在要讲为什么会接着玩，先讲不断来回的感觉，还是第一场结果？',
         [('自由来回，一段没比分的时间就能玩很久', 'a'), ('第一场结果，打完以后很想再看一次', 'f')], 'STORE FREEHIT AI'),
        ('调过两档难度的印象', 'AI 难度调过两回以后，记得最牢的是原来一直用的那档，还是昨天第一次开的那档？',
         [('原来那档，能对照自己每次玩出来的区别', 't'), ('第一次的新档，那局的过程和之前很不同', 'i')], 'AI STORE'),
        ('一次在球墙一次在四区', '球墙和四区小游戏都玩过。哪次结束后，你会自然地说今天这个玩够了？',
         [('球墙，看了一组读数就觉得这次有了记录', 'navigation_information_review'), ('四区，整个挑战做完更有收尾感', 'f')], 'LAB WALL'),
    ]),
    ('记住的是界面还是完整体验', '回顾已自定预设中的虚拟视觉或练习决策。', [
        ('球的标志或小屋反光', '你分别改过球的视觉效果、换过不同光线的球室。哪次更让你觉得这个虚拟场景是你选的？',
         [('改球的效果，很快就能在预览里看到差别', 'creative_edit_trial'), ('换球室，感觉像去了另一个地方', 'a')], 'VIS ROOMS'),
        ('靠球拍预设还是发球机预设', '菜单里既有自己留的球拍预设，也有发球机预设。重新打开最想先找回哪一套？',
         [('球拍，使用那套已经有了习惯', 'a'), ('发球机，有几个练习能从那套接上', 'y')], 'PADDLE BALL'),
        ('同屏旁观或自己只看了成绩', '你给别人开过电脑旁观画面，也曾只管自己打完。现在更愿意回忆的是有人一起看，还是自己慢慢完成？',
         [('有人一起看，他还记得我当时说了什么', 'g'), ('自己打完，我更记得那局最后的感觉', 'f')], 'SPECTATE STORE'),
    ]),
    ('重开游戏最想找哪个乐趣', '从已体验项目中提取真实再玩偏好。', [
        ('恢复以前某个设置', '换过虚拟球拍位置，也改过发球机配置。回想那晚，哪个变化更让你想下次继续调？',
         [('球拍位置，第一次注意到小变化也看得出来', 'a'), ('发球机设置，还想试自己没存过的一套', 'creative_edit_trial')], 'PADDLE BALL SPECTATE'),
        ('第一个能跟上的 AI 回合', '开过少失误对练和普通对练。现在最愿意再开哪一次的模式？',
         [('少失误，喜欢一段来回持续长一点', 'a'), ('普通，想看自己下一次会遇到什么', 'i')], 'AI FREEHIT'),
        ('发球练习或真正的一局 AI', '你玩过单独发球练习，也打完过 AI 计分。最愿意再打开的是可以反复试的练习，还是有结算的一整局？',
         [('反复试的练习，能用很短时间就接着玩', 'pace_flexible'), ('有结算的一局，喜欢玩到比分定下来', 'f')], 'SERVE STORE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ETTPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'ETT_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)],
                             design_purpose=purpose,
                             interpretation_boundary='适用于本人已在 Windows SteamVR 正式版打开的单人项目。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='eleventabletennispc', title='Eleven Table Tennis（VR 乒乓球）', game_ids=['steam-488310'],
              scope='Windows SteamVR 正式本体，AI 单人、自由对打、发球机和小游戏、内置场景和 PC 旁观画面。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['英文商品名附中文玩法说明，Steam 有简中界面和 180 篇简中评测。Quest 商店原生应用是另一个发行入口。',
                               '按已发布的 SteamVR 本体模式核，未采用透视混合现实、限时在线竞技、回放规划和付费桌台。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='Eleven Table Tennis · Windows SteamVR', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
