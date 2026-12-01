"""Original Windows questionnaire for GUILTY GEAR Xrd -SIGN-."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/376300/GUILTY_GEAR_Xrd_SIGN/?l=schinese'
EN = 'https://store.steampowered.com/app/376300/GUILTY_GEAR_Xrd_SIGN/?l=english'
STORY = 'https://www.youtube.com/watch?v=z3HXXg1Jq5A'
TUTORIAL = 'https://guiltygear.wiki.gg/wiki/Guilty_Gear_Xrd_-Sign-_script/Tutorial'
ACHIEVEMENTS = 'https://steamcommunity.com/stats/376300/achievements'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'GGXRDSIGN_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam 简中 · 罪恶装备 未知次元-征兆', STEAM,
           'Arc System Works 独立的 -SIGN- Windows Steam 版于 2015-12-09 发售，有简中界面和字幕；店页含中文正式用名。',
           'Steam 本体身份用 376300，排除 -REVELATOR-、REV 2、-STRIVE-、合集和付费配色。', 'official_store'),
    source('DEV', 'Arc System Works · SIGN PC 专站',
           'https://www.arcsystemworks.jp/steam/ggxrd-sign/en/',
           'Windows 版本、1–2 人、17 角色总阵容，明确列为 Xrd 首作；Sol、Ky、Bedman 等可由实机确认。',
           '题目以基础角色和实际解锁的功能为准，不把全部阵容等同默认可用。', 'official_product'),
    source('MODES', 'Arc System Works Steam · 教程、练习和单机',
           EN,
           '本体包含 Sin 与 Sol 的教学、分开的练习项目、画廊、M.O.M. 和动画式故事；有本地双人。',
           '仅题目引用实际本体菜单，不写后续版本的教程关卡、角色或当下的网络状态。', 'official_store'),
    source('LESSONS', 'SIGN 教程实录文本 · Sin、Sol 与三色硬直取消', TUTORIAL,
           'SIGN 教程是 Sin 和 Sol 的对话及独立课；第 33、34、35 项各示范红、黄、紫 Roman Cancel，课程还有防御、移动和 Burst。',
           '只问玩家如何学习虚构画面，颜色和输入不借用 -STRIVE- 规则，不提供可外用技术。', 'firsthand'),
    source('SYSTEM', 'Arc System Works · SIGN 系统',
           'https://www.ggxrd.com/cs/system.html',
           '本作的对局界面显示血条、Tension、Burst 等；Roman Cancel 可在特定状态下用，具有放慢屏幕和衔接动作的演出。',
           '使用 Windows 版同有的规则，不写主机更新专属内容、不给游戏操作串。', 'official_product'),
    source('PRACTICE', 'Steam 成就确认 · 任务与挑战',
           'https://steamcommunity.com/id/Timedr/achievements/376300',
           '本体成就分别统计 Challenge 和 Mission；Steam 商店明确列各种练习，玩家可在连段挑战练熟某个角色。',
           '使用已有项目，不移植 -REVELATOR- 中重做的入门关，也不绑定线上成就。', 'official_store'),
    source('DEMO', 'SIGN 实录 · Faust 连段示范',
           'https://www.youtube.com/watch?v=vx13O4q_GyI',
           '使用 SIGN 的 Challenge 示范模式展示 Faust 的练习，PC 本体同有 Challenge 项目。',
           '以同款正式游戏一致的菜单和角色为限，不带主机专用控制提示。', 'firsthand'),
    source('MOM', 'Steam · 奖牌富翁模式 M.O.M.', EN,
           '本体单人 M.O.M. 可通过获得的游戏内奖励和技能改造角色；官方举 Ky 装 Sol 的 Gunflame 为例。',
           '只问虚构技能、可见奖牌、已有奖励和角色画面，不写现实财务或者付费解锁。',
           'official_store'),
    source('MOMPC', 'SIGN · Steam 单人 M.O.M. 实录说明',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=573073472',
           '本体成就指南分列 M.O.M. 奖牌、道具使用、等级与挑战计划，可看个人已解锁与未完成内容。',
           '题面只问当下已出现的选项，不写具体连续技、刷资源动作或数值。', 'firsthand'),
    source('CH1', 'Arc System Works · SIGN 故事第一章',
           'https://www.youtube.com/watch?v=o9gfEgQj8XY',
           '开发者发布的第一章拍到 Sol、Sin、Ky 等人在 Ramlethal 宣言后所面对的处境。官方故事播放与街机录像分开。',
           '视频用于核对本体的剧情，并非需要去网站观看才能答题。'),
    source('STORY', 'Windows 正式实录 · SIGN 剧情各章', STORY,
           'PC 故事实录有第 1 章 Devastation、第 5 章 Sign 等多个部段；相同作品的官方逐章发布可验证起止。',
           '按看过的分段回答，采用剧场叙事，不假设故事里能选择分支。', 'firsthand'),
    source('ARCADE', 'SIGN 游戏剧情实录 · 各角色街机开头',
           'https://guiltygear.wiki.gg/wiki/Guilty_Gear_Xrd_-Sign-_script/Arcade',
           '分别记录 Sol、Ky、Bedman、Ramlethal 的街机事件，展示同一时期各人的起点。',
           '只选本作已玩街机与主线的关系，未使用续作同角色片段。', 'firsthand'),
    source('GALLERY', 'Steam · 插画和 BGM', EN,
           'PC 本体的 Gallery 允许打开已解锁的插画与背景音乐；成就和本体流程证实可独立浏览。',
           '只使用已拥有的本体菜单项目，题目不绑定付费原声或语音包。', 'official_store'),
    source('VISUAL', 'Arc System Works · SIGN Steam 官方简中预告',
           'https://www.youtube.com/watch?v=WaNRjFkS1HM',
           'PC 宣传片展示本体的 3D 模型、动画式镜头和原版角色动作，标题明确为“罪恶装备 未知次元-征兆”。',
           '视觉选项只问玩家的观看体验，不承诺另有照片模式。'),
]


GROUPS = [
    ('再学哪一段', '使用 Sin、Sol 课程与训练菜单，比较不同的学习选择。', [
        ('看 Sin 和 Sol 教学或直接练', '刚学会前几项。你会继续听 Sol 给 Sin 讲，还是回训练房自己试一会？',
         [('接着听，想先知道两个人接下来示范什么', 'r'), ('自己练，想看离开提示还能不能顺手做出来', 't')], 'MODES LESSONS'),
        ('红取消或黄取消练习', '教程里红和黄两种取消都见过。下一轮你想重做红取消，还是先试没弄熟的黄色？',
         [('重做红色，想把刚记住的那段动作接顺', 't'), ('试黄色，想对照屏幕慢下来时有何不同', 'i')], 'LESSONS SYSTEM'),
        ('紫取消一课或先过另一项', '紫色取消那课总触发不出来。你想留下再看一次演示，还是先回前面把防御练熟？',
         [('留下看紫色，想找到自己和演示做得不同的地方', 'navigation_information_review'), ('回防御，想把已经会一半的内容先练稳', 'f')], 'LESSONS SYSTEM'),
    ]),
    ('练习模式选哪一种', '三个不同的真实单机训练目的，不把熟练当好坏。', [
        ('Faust 挑战演示或先自己试', 'Faust 的一条挑战还没打过。你先看演示，还是先照自己理解试一遍？',
         [('先看演示，想看看那几下在画面上怎么接', 'navigation_information_review'), ('先试一遍，想知道自己最自然会从哪下开始', 'creative_edit_trial')], 'PRACTICE DEMO'),
        ('任务列表或角色挑战', '挑战和任务都能进。今天想练得更像一场对局，还是接着完成自己角色的一条连段？',
         [('去任务，想习惯屏幕突然变成一段常见局面', 'i'), ('接着做挑战，想把昨晚差一点的那条接上', 'f')], 'MODES PRACTICE'),
        ('保留熟角色或换一项', 'Sol 的挑战做顺了。现在你要接着练他的下一项，还是换 Ky 试第一项？',
         [('继续 Sol，想看看已有手感能一路接到哪', 'f'), ('换 Ky，想看看菜单上的同类练习会怎么变', 'i')], 'PRACTICE DEV'),
    ]),
    ('同屏选人时会改什么', '结合真实基础角色、同屏与选择，避免依赖额外角色。', [
        ('Sol 或 Bedman', '朋友来同屏。再开一把，你会留在熟悉的 Sol，还是试试躺在床上的 Bedman？',
         [('留 Sol，想借熟悉的节奏看看朋友改变了什么', 'p'), ('试 Bedman，想看他的动作和画面怎么对上', 'i')], 'DEV MODES VISUAL'),
        ('朋友选了 May 后的选择', '对方选了 May。你想继续用上把的 Ky，还是换 Ramlethal 看一场新的搭配？',
         [('继续 Ky，想把刚才没接顺的节奏接回来', 't'), ('换 Ramlethal，想看看两人同台时画面会怎样', 'creative_edit_trial')], 'DEV MODES VISUAL'),
        ('固定组合还是轮一位', '本地对战已打了好几轮。你们再开一场时，你想留两人原来的组合，还是请对方也试个新角色？',
         [('留原组合，想让这回更能看出彼此熟了多少', 'p'), ('一起换人，想看我们各自会留意哪些新动作', 'r')], 'DEV STEAM'),
    ]),
    ('奖牌富翁模式里换不换', '用本体 M.O.M. 的配装、进度和角色，不使用现金。', [
        ('Ky 试用 Gunflame', 'M.O.M. 的 Ky 已能装备 Gunflame。你会马上装来玩一轮，还是先留原来的配置？',
         [('装来试，想看看 Ky 身上出现 Sol 动作的样子', 'creative_edit_trial'), ('保持原样，想先看看现在这套能走到哪', 'p')], 'MOM MOMPC'),
        ('点下一个已开挑战还是回看道具', '奖牌富翁刚打出新奖励。你会先打开道具栏看看，还是打下一场再一起整理？',
         [('先看道具，想知道刚拿到的东西能改哪一项', 'management_status_review'), ('打下一场，趁刚才的操作还记得继续接上', 'f')], 'MOM MOMPC'),
        ('试一套已有装配或继续上一阶', 'M.O.M. 已有第二套想试的配法。接下来你想先换，还是留原装再打一项？',
         [('换一套，想看看同角色换掉一项会有多大差别', 'creative_edit_trial'), ('先留着，想把刚才那轮的结果再核一下', 't')], 'MOM MOMPC'),
    ]),
    ('画廊里先点哪里', '用实际解锁的音乐和插画做独立菜单选择。', [
        ('先看角色图或听音乐', '画廊新增了角色插画和 BGM。刚回来，你会先打开哪一边？',
         [('角色插画，想看看平时对局顾不上看的衣服细节', 'a'), ('BGM，想把对局里只听到一截的曲子听完', 'f')], 'GALLERY VISUAL'),
        ('听熟悉的曲或补一张未知图', '画廊里有你常听的曲子，也有一张刚解锁的画。只剩几分钟，你先点什么？',
         [('熟曲，想从前奏把常听那一段再听一遍', 'p'), ('新画，想看看解锁了什么角色或场景', 'i')], 'GALLERY'),
        ('留下看画或用熟角色开街机', '刚看完自己喜欢的角色插画。是接着翻画廊，还是用他开一趟街机？',
         [('继续翻，想看看画里还有哪个角度没见过', 'a'), ('开街机，想看看这些细节动起来认不认得出', 'creative_edit_trial')], 'GALLERY ARCADE VISUAL'),
    ]),
    ('剧情用哪种顺序看', '基于 SIGN 街机前情和独立动画章节，按真实选择。', [
        ('先看第一章或打 Sol 街机', '第一次想弄清 Ramlethal 的事。你先看故事第一章，还是先走一遍 Sol 的街机开头？',
         [('点第一章，想尽快看清几个人怎么碰到一处', 'a'), ('走 Sol 的街机，想先看他是怎么走到这一步的', 'y')], 'CH1 STORY ARCADE'),
        ('Sign 这一章中途停下或看完', '故事播到第五章《Sign》。今天时间不多，你会在这一段停下，还是把本章看完？',
         [('先停在这里，下次有空再从这一段接着看', 'pace_flexible'), ('看完这章，想让今天这段剧情有一个收尾', 'f')], 'STORY'),
        ('Bedman 街机和下一章', '故事刚看到 Bedman 出现。接下来你去补他的街机，还是顺着故事继续看？',
         [('补他街机，想知道他独自登场时会说什么', 'i'), ('继续看，想先知道眼前几个人怎么走下去', 'f')], 'STORY ARCADE'),
    ]),
    ('对局里看哪个提示', '用本作虚构时间、量表和练习目标观察注意点。', [
        ('有气时留量表还是试取消', '本地练习时 Tension 已经够用。你想试一下刚学的取消，还是留着气再走几下？',
         [('试取消，想看看屏幕慢下来时我能接住什么', 'creative_edit_trial'), ('留着气，先把这段自己熟悉的节奏走完', 'p')], 'SYSTEM LESSONS'),
        ('Burst 提示或一段手上节奏', 'Burst 显示已经亮了。练习下一段，你会照着提示试一次，还是专心把基本动作接顺？',
         [('试一次 Burst，想熟悉灯亮到触发的感觉', 'i'), ('先练基本动作，想知道自己还容易断在哪一下', 't')], 'SYSTEM LESSONS'),
        ('回头找颜色课还是照常打一轮', '实战里取消的颜色和预想不同。你想回教学核对，还是再开同角色试着比较？',
         [('回课里核对，想弄清自己刚看见的是哪种', 'navigation_information_review'), ('再开一轮，想用熟角色在同样节奏里多看一次', 't')], 'SYSTEM LESSONS'),
    ]),
    ('这会儿最想开哪种一局', '按本体街机、同屏、人机等入口安排剩余时间。', [
        ('街机看 Ky 或同屏与朋友', '想看看 Ky 的街机对白，朋友也正好在旁边。你想先跑街机，还是先约他打一场？',
         [('跑街机，惦记刚才没看完的那段对白', 'f'), ('先同屏，想看看他第一次会挑到谁', 'r')], 'ARCADE MODES STEAM'),
        ('单人走街机或做最后一个任务', 'Faust 的街机还没走过，任务列表也只差一项想做的。今天只够一边，你选什么？',
         [('去街机，想看看他的开场和其他角色有多不同', 'i'), ('去任务，想趁还记得这题把它做完', 'f')], 'ARCADE PRACTICE'),
        ('把镜头演出看完或立刻下一轮', '同屏一局刚结束，胜利演出出来了。你想看到角色说完，还是回选人准备下一把？',
         [('看完，喜欢最后突然能看清角色的表情', 'a'), ('回选人，想趁记得上一把手感继续接', 't')], 'STEAM VISUAL'),
    ]),
    ('一幕画面为什么会记住', '回想本作真实视觉和角色形象。', [
        ('Bedman 的登场与 Ramlethal', '刚想到 SIGN，你最先记住的是 Bedman 躺着登场，还是 Ramlethal 身边的大剑？',
         [('Bedman，先想到这床出现在格斗游戏里有点好笑', 'a'), ('Ramlethal，两把大剑一起进画面时我就记住了', 'game_recording')], 'VISUAL DEV ARCADE'),
        ('Sol 火焰和 Ky 的角色服装', '回想同屏对局，你先想到 Sol 动作中的火光，还是 Ky 在画面上的轮廓？',
         [('火焰光，一下就知道这人又要做哪个动作', 'navigation_information_review'), ('Ky 的轮廓，喜欢从对局转到近景时那套设计', 'a')], 'VISUAL MODES'),
        ('对局的收尾或画廊静图', '角色胜利演出和画廊里的插画都见过。哪一种更容易让你马上想起 SIGN？',
         [('胜利演出，记得最后一刻镜头转开的速度', 'a'), ('画廊插画，记得我特地回去看过一个细节', 'game_recording')], 'GALLERY VISUAL'),
    ]),
    ('哪些学习变化让你愿意再试', '只回忆真实学习及已玩的本地配置。', [
        ('先看懂颜色或第一次连上', '学 Roman Cancel 时，你先想到第一次看懂颜色提示，还是第一次把它接进一整段？',
         [('看懂颜色，当时终于知道不同提示指的是什么', 'navigation_information_review'), ('接进整段，练了几回以后第一次觉得自己能接稳', 't')], 'LESSONS SYSTEM'),
        ('任务练成或同屏用出', '记得自己通过一项训练任务，也终于在同屏实际用过一次。哪件事更让你愿意再练？',
         [('通过任务，喜欢把一个明确条件做清楚', 'f'), ('同屏用出来，记得第一次自己没等提示就跟上了', 't')], 'PRACTICE STEAM'),
        ('用常用角色或奖牌富翁异装', '回想重复玩得最久的角色，会先想到原来的打法，还是他在 M.O.M. 里装上其他动作的时候？',
         [('原来那套，喜欢重复玩以后按键和节奏都变熟', 'p'), ('换了动作那次，觉得自己还能把熟角色玩出新样子', 'creative_edit_trial')], 'MOM DEV'),
    ]),
    ('世界故事里想重看谁', '回忆街机和动画事前事后的不同人物。', [
        ('Ramlethal 的台词或同一件事的另一边', '讲 SIGN 的开头时，你比较想先提 Ramlethal 的宣言，还是说说 Sol 和同伴后来在做什么？',
         [('Ramlethal 的宣言，喜欢开局就给后面留个大问题', 'a'), ('Sol 和同伴，想看到几个人听到后各自做了什么', 'r')], 'ARCADE CH1 STORY'),
        ('Bedman 单独亮相或三人推进故事', '街机里的 Bedman 和故事第一章里 Sol、Sin、Ky 那一段，你更想回看哪个？',
         [('Bedman，记得他一登场就让人猜他到底想什么', 'a'), ('Sol 一行，喜欢看认识的人怎样一起把事情接下去', 'r')], 'ARCADE CH1'),
        ('有声音的故事还是想重新看图', '故事已经看过，再打开 SIGN 时你更想看第五章《Sign》，还是回画廊看角色图？',
         [('第五章，想到那一段就想重听人物当时的话', 'a'), ('角色图，想把之前在动画里没看清的地方找一找', 'navigation_information_review')], 'STORY GALLERY'),
    ]),
    ('复玩时想留下些什么', '基于奖牌、熟人和收藏的真实回看。', [
        ('奖牌或挑战成就', '两件事都做过后，M.O.M. 打出一项新记录和角色挑战终于完成，哪种你更愿意记下？',
         [('M.O.M.，喜欢上次缺的一块结果这次补上了', 'game_recording'), ('角色挑战，最记得原来一直卡的那一小段', 't')], 'MOMPC PRACTICE'),
        ('同屏再选一次或街机剧情', '隔一阵想回 SIGN。让你更容易开游戏的是老朋友又在旁边，还是一位角色的街机没走完？',
         [('老朋友，想重新看我们各自会怎么选人', 'r'), ('街机，惦记那个人还有一段故事没看', 'f')], 'STEAM ARCADE'),
        ('记住一首 BGM 或一幅设定图', '现在要留下一个最能让你想起 SIGN 的东西，你会留画廊里那首曲子，还是一幅最爱看的图？',
         [('留音乐，一听开头就回到那时常开的界面了', 'a'), ('留图，角色身上几个小地方一直看不腻', 'game_recording')], 'GALLERY VISUAL'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'GGXRDSIGNPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'GGXRDSIGN_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 -SIGN- 独立 Windows Steam 版已经体验过的场景作答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='ggxrdsignpc', title='罪恶装备 未知次元-征兆（GUILTY GEAR Xrd -SIGN-）',
              game_ids=['steam-376300'],
              scope='2015 -SIGN- Windows Steam 独立本体：教程、任务、挑战、同屏、奖牌富翁、画廊及本体剧情。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['中文名来自 Arc System Works 简中发布和 Steam 本体。请保留 SIGN 以区分后续 Xrd 版本。',
                               '采用本体基础人物或本人已经打开的内容，故事里的 Sin 等可用来指认场面，无 DLC 或联机依赖。',
                               '所有动作限游戏面板、虚构演出与体验。避开现实使用和具体按键打法。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='罪恶装备 Xrd -SIGN- · Steam PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
