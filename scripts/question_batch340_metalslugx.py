"""Original questionnaire for the standalone Steam Windows port of METAL SLUG X."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/312610/METAL_SLUG_X/?l=schinese'
HISTORY = 'https://www.snk-corp.co.jp/us/anniversary/metalslug30th/history/'
PC = 'https://www.youtube.com/watch?v=l3n2ynnTY8A'
AC = 'https://www.youtube.com/watch?v=JHehUKBScLM'
ACHIEVEMENTS = 'https://steamcommunity.com/stats/312610/achievements'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'MSX_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam · METAL SLUG X Windows 单独发行', STEAM,
           'SNK 和 Dotemu 的独立 PC 正式版，街机模式 1 至 6 关，任务模式重玩已到过的关卡，有设置和本地合作。',
           '范围不含初代、二代、三代、XX 或所有合集；不写联机用题。', 'official_store'),
    source('CN', 'SNK 简体中文新闻 · 合金弹头X',
           'https://www.snk-corp.co.jp/cn/press/2019/020101/',
           'SNK 新闻通稿明确使用“METAL SLUG X (合金弹头X)”区分随后推出的 XX；Steam 正式本体页保留英文。',
           '新闻中的 XX 特性不属于 X。中文称呼不代表 X 的 Steam 游戏界面本地化。', 'publisher_press'),
    source('PORT', 'SNK · 独立 Steam PC 版上市资料',
           'https://game.snk-corp.co.jp/press/pdf/141003_01.pdf#page=1',
           '2014 年的 PC 发行资料含街机和任务模式、1 至 2 位玩家与游戏 HUD 画面；两种模式范围可由 Steam 同 App ID 复核。',
           '用实际 PC 主菜单、角色选择和结算，主机专属任务和画廊不在题库。', 'publisher_press'),
    source('X', 'SNK 周年回顾 · X 新增内容', HISTORY,
           'X 以二代为基础调整摆放与首领位置，新增 Iron Lizard 和 Drop Shot；食物可触发夸张外观变化。',
           '新增道具只问动画、得分与玩家感受，不写打击策略，也不把三代分支系统搬进 X。', 'official_product'),
    source('CAST', 'Steam PC 流程与 SNK 周年回顾 · 四人选择', PC,
           'PC 流程在关卡前显示 Marco、Tarma、Eri、Fio。周年资料说明四人选项、骆驼和木乃伊行为由二代延续。',
           '玩家选择源于外观、习惯与本地结伴，不假定 Steam X 四人拥有分职业属性。', 'firsthand'),
    source('OPENING', 'Steam PC 实录 · 第 1、2 关',
           'https://www.youtube.com/watch?v=l3n2ynnTY8A&t=1s',
           '00:00 第 1 关黄昏/夜色沙地和骆驼，首领为 Iron Nokana MKII；05:58 开始第 2 关遗迹、木乃伊和高低平台。',
           '只问游戏场景、夸张坐骑及关卡重玩，不写真实设施、武器和伤害。', 'firsthand'),
    source('LATE', 'Steam PC 实录 · 第 3 关到最终关', PC,
           '14:20 第 3 关甲板及金色游戏载具；22:39 第 4 关城镇和船；28:40 第 5 关地铁，40:12 最终关及外星飞船。',
           '各关按 X 本身的固定流程和已进任务；不会要求三代独有的分支。', 'firsthand'),
    source('MOMENTS', '原版实录 · 分章画面与救援结算', AC,
           '本作六关完整录像，含计时、人物经过放出俘虏的动画，结算统计人物和分数；第 3 关金色载具与空中载具，第 4 关城市和水面。',
           '用实录中与 PC 对应的场面，不写精确藏点、数值或改用其他平台的菜单。', 'firsthand'),
    source('COOP', 'Steam Windows 同屏实录 · 两人合作',
           'https://www.youtube.com/watch?v=N62js-vy9kE',
           'Steam PC 画面展示本地同屏双人；Steam 功能栏也列本地合作，任务模式可复玩已开的关。',
           '只问同一机器上的已玩体验；不要求两套外设必须使用某种方式。', 'firsthand'),
    source('VIDEO', 'Steam Windows · 扫描线显示',
           'https://www.youtube.com/watch?v=pjHB3_in6yI',
           'Windows Steam 正式版实录以游戏内 100% 扫描线选项展示画面；Steam 官方列设置菜单的画面、音量和键位。',
           '只使用本体菜单，不装滤镜、修改游戏文件或借助模拟器。', 'firsthand'),
    source('PC', 'Windows 双轮流程 · 普通和高难度', PC,
           '同一正式 PC 实录从 00:00 展示普通首关，1:00:18 展示 Very Hard 下从同一处开始。',
           '只问设定和个人体验，不列各档实际差别、速度或具体过关策略。', 'firsthand'),
    source('SCORES', 'Steam 成就 · 任务进度和续关', ACHIEVEMENTS,
           '有 1 至 5 关、完成全部、救人、收道具、与朋友玩、不中途续关的成就；一局可自己关注不同结果。',
           '这些是游戏成就与统计，不承诺正常获得线上排名，也不写刷分路线。', 'official_store'),
    source('FINISH', 'X 的街机演出实录 · 终关与片尾',
           'https://www.youtube.com/watch?v=VSvjEGNWWpo&t=1931s',
           '32:11 对应最终场面反转，36:40 对应结局与演职员画面，PC 流程亦保留该关内容。',
           '只问已体验动画或重玩场景，不把视频本身的放大滤镜当原版游戏设置。', 'firsthand'),
]


GROUPS = [
    ('开局是从头还是挑一关', '六关街机流程与任务菜单的取舍。', [
        ('首关街机和遗迹第二关', '今天只有十来分钟。你愿意从街机模式重开，还是直接点已开的遗迹第二关？',
         [('重开，从沙地走到哪就算玩到哪', 'pace_flexible'), ('直点遗迹，只想看看上次没玩好的那一段', 't')], 'STEAM OPENING'),
        ('第 3 关和第 5 关的单关重玩', '甲板第三关和地铁第五关都能单选。下一局想先回哪边？',
         [('去甲板，想再看看金色载具出现后的画面', 'a'), ('去地铁，想把之前不熟的那一截重新走顺', 't')], 'STEAM LATE'),
        ('终关飞船或第四关城市', '最后一关已解锁。你想直接去看飞船，还是回第四关重走城市？',
         [('去终关，想把剩余时间留给最后的演出', 'a'), ('回第四关，想把上次走得太快的街景看完', 'f')], 'STEAM LATE FINISH'),
    ]),
    ('画面与声音的设置', '只问正式 Steam 内置的视觉、音量与操作类别。', [
        ('沙地夜色开扫描线或看干净画面', '重玩首关的沙地夜景，你想加扫描线看看，还是留干净的像素画面？',
         [('加扫描线，想让开场看起来更像旧街机', 'a'), ('留干净画面，想看清屋檐和远处的细节', 'navigation_information_review')], 'OPENING VIDEO STEAM'),
        ('地铁专心背景还是调音乐声', '第五关重玩时，画面和音效挤在一起。你会先调音量，还是留原声试着看清背景？',
         [('调音量，想分清到底是哪一层声音影响自己', 'creative_edit_trial'), ('留原声，想依照刚才的游戏感觉再走一趟', 'p')], 'LATE VIDEO STEAM'),
        ('新手柄先改键还是打一小关', '换了手柄，又准备进那段有骆驼的首关。先改键，还是用现在的键位试一把？',
         [('先改，想让手上一直熟的动作还是在老位置', 'y'), ('打一把，想亲手试过再决定哪里值得调', 'creative_edit_trial')], 'OPENING STEAM'),
    ]),
    ('谁来跑这一趟', '选项围绕角色外观和本地双人安排。', [
        ('Marco 或 Fio', '这次还是从第一关开。你会留在自己熟悉的 Marco，还是换成 Fio？',
         [('Marco，习惯一路都认得那身装扮', 'p'), ('Fio，想看看换一位上沙地是什么样', 'creative_edit_trial')], 'CAST OPENING'),
        ('本地搭档选过角色以后', '本地双人选人时，朋友已经选了 Eri。你会选熟悉的 Tarma，还是换没怎么用过的 Fio？',
         [('选 Tarma，画面挤起来时一眼能认到自己', 'p'), ('换 Fio，想让这次和以前的组合有点不同', 'creative_edit_trial')], 'CAST COOP'),
        ('自己试或和朋友从遗迹开始', '任务菜单里的遗迹刚开。朋友能来同屏，你会请他从这里一起走，还是先自己试一遍？',
         [('请他一起走，想看看我们会注意到哪些不同细节', 'r'), ('先自己试，想按自己节奏把每个平台看清楚', 't')], 'STEAM COOP OPENING'),
    ]),
    ('见到可搭的游戏载具', '借骆驼与虚构载具的画面和操作感切换，题面不含实物技术。', [
        ('沙地的骆驼或步行', '首关见到骆驼。这一把你想上去过一段，还是留在地面按原来的节奏走？',
         [('上骆驼，想重看角色坐上去以后怎么晃', 'a'), ('留地面，想试一下熟悉的步伐能不能全程接上', 't')], 'OPENING X'),
        ('金色载具或飞行载具', '第三关金色小车和飞上去的载具都见到过。重玩时你想先试自己没用熟的哪个？',
         [('选金色小车，想知道它跳过甲板起伏时什么感觉', 't'), ('选会飞的，想从高一点的地方重看甲板', 'i')], 'LATE MOMENTS'),
        ('自己开过后换给搭档', '两人正在玩甲板关。上回是你先搭载具，这次还想自己先试，还是留给搭档？',
         [('自己先试，想对比上次没摸熟的那段', 't'), ('先留给搭档，想看他会怎么用这个位置', 'r')], 'LATE MOMENTS COOP'),
    ]),
    ('换外观和捡道具的乐趣', '把 X 改版特性落实到实际道具和卡通形态。', [
        ('木乃伊动画或快点恢复', '第二关变成木乃伊了。你会留一会儿看看动作，还是找到恢复道具就用？',
         [('留一会儿，想看看变身后原来的姿势成了什么样', 'a'), ('先恢复，想把接下来的平台用平时的节奏跳完', 'p')], 'OPENING X MOMENTS'),
        ('第四关食物或保持原来的走法', '第四关路上的食物已经见过。再玩时你想多捡几样看变身，还是照原先的节奏路过？',
         [('多捡几样，想看看吃多了走起来会变成什么样', 'creative_edit_trial'), ('照原先节奏走，想看看没停下来这段能接多长', 't')], 'X LATE'),
        ('X 的两种新增道具动画', 'Iron Lizard 和 Drop Shot 都捡过了。回任务模式时，你最想再试哪一种的动画？',
         [('Iron Lizard，想看小车一样的像素画怎么跑', 'a'), ('Drop Shot，想看看弹跳的节奏和之前有何不同', 'i')], 'X MOMENTS'),
    ]),
    ('游戏计分里要留哪些', '用救援名单和本局结果安排短期目标，不写隐藏点指引。', [
        ('额外找个俘虏或继续走主线', '上次在遗迹漏救了一个人。再打一遍，你会找找他在哪，还是想把主线走完？',
         [('留意漏项，想知道哪个位置是我上次走快了', 'navigation_information_review'), ('先跑主线，想把今天预定的几关连着走过去', 'f')], 'MOMENTS SCORES OPENING'),
        ('同屏看看结算或接下一关', '和朋友打完甲板关。你想停一下看救援名单，还是接着开下一关？',
         [('看名单，想知道我们刚才各留意到的地方有何不同', 'r'), ('接下一关，趁刚配合顺了继续往前', 'f')], 'MOMENTS LATE COOP'),
        ('重新看分数还是换熟悉角色', '刚在第四关打出自己满意的分数。再玩一轮，你会保持角色作对照，还是换一个人试试？',
         [('保持角色，想看这次同样条件下成绩会不会更稳', 't'), ('换人，想让自己再专注一点画面里的变化', 'i')], 'MOMENTS LATE CAST'),
    ]),
    ('遇到要重来的节点', '按原生续关和已经开的任务选择不同节奏。', [
        ('地铁续下去或待会单练', '第五关在地铁里失手，续关还可用。你想接着玩，还是回任务菜单专门重开这一关？',
         [('先续，想知道这一趟连起来最后能走多远', 'f'), ('单练第五关，想从头把不记得的段落接顺', 't')], 'STEAM SCORES LATE'),
        ('街机普通或试高难度', '普通下已经顺利走过首关。下一次你想留普通，还是换高难度，从夜里的沙地再试？',
         [('留普通，想记住自己哪里已经比第一次顺', 't'), ('换高难度，想看同一个开场会多多少变化', 'i')], 'OPENING PC'),
        ('两个人当场接上或先短暂停一停', '两人在城市那一关一块卡住了。接下来想续关，还是回菜单聊一会再重来？',
         [('续关，趁刚才的配合还有感觉先接上', 'f'), ('先回菜单，想听听对方刚才看到了什么', 'r')], 'COOP STEAM SCORES LATE'),
    ]),
    ('结束一局后看哪个场面', '让本体有代表性的场景成为可选的复玩目标。', [
        ('看首关新首领或遗迹上行', '任务模式可以单选了。你愿意再看首关最后那台大机器，还是重玩遗迹里一直往上跳的一段？',
         [('回首关，想看看机器刚占满画面那一下', 'a'), ('回遗迹，想把有落差的那串平台接顺', 't')], 'X OPENING STEAM'),
        ('地铁背景或港口船的演出', '地铁和第四关都打过。只来得及重玩一关，你会去哪？',
         [('去地铁，想留意上次没注意的每段背景', 'navigation_information_review'), ('去第四关，想再看看从楼房转到水面的画面', 'a')], 'LATE STEAM'),
        ('继续看结尾字幕或回菜单重玩', '终关飞船段收尾后，字幕出来了。你会看完，还是回菜单选一关再玩？',
         [('看完，想记住结尾所有画面是怎么接过来的', 'a'), ('回去选关，还有一个场景只来得及打过一次', 'i')], 'FINISH STEAM'),
    ]),
    ('哪段画面最像这作', '辨认 X 的重制呈现而不是问系列常识。', [
        ('夜色沙地和甲板金车', '想起 X，你先想到首关夜色，还是第三关那台金色小车？',
         [('夜沙地，记得刚开局室外天色是什么样', 'a'), ('金色小车，只要看到它就想起那段甲板', 'game_recording')], 'OPENING LATE MOMENTS'),
        ('遗迹木乃伊或城市里的食物变身', '在 X 里见过木乃伊和吃多后的外观。现在先想起哪种动作？',
         [('木乃伊，记得一变身连原来的步伐都不一样', 'a'), ('食物变身，喜欢看到捡道具太顺手的后果', 'i')], 'X OPENING LATE'),
        ('像素城市和终关动画', '最想拿哪一幕介绍《合金弹头 X》的画风？',
         [('第四关从城市过到水面，背景一直有新东西', 'a'), ('终关飞船出现后的一段，画面变化跟前面差太多', 'i')], 'LATE FINISH'),
    ]),
    ('过关以后记得哪件小事', '用公开可见的游戏结果和具体场面回想。', [
        ('一串救援名单或完成新关', '玩过的关里，有次结算名单很长，也有次终于通过一关。你更爱提哪件？',
         [('名单那次，记得我原来根本没看到有这么多人', 'game_recording'), ('过新关那次，想起以前总在同一个地方断掉', 'f')], 'MOMENTS SCORES'),
        ('第一次独立重玩或共用屏幕', '任务模式里单独重打一关，和两个人同屏一起过一关，哪次更像你想再来一次的体验？',
         [('单独重打，喜欢只盯自己今天想看的那一段', 'p'), ('一起过关，喜欢朋友看到的细节和我不一样', 'r')], 'STEAM COOP'),
        ('结算数字或游戏转场', '打完地铁之后，最记得的是结算上那串数字，还是地上转进隧道的变化？',
         [('数字，想着那一把到底玩顺了多少', 'game_recording'), ('进隧道，记得背景一下暗下来的感觉', 'a')], 'LATE MOMENTS'),
    ]),
    ('同屏搭档里哪一次更会留住', '用游戏本地多人角色、节奏和路线回顾。', [
        ('两个角色的选择或同时过平台', '本地双人时，更容易记得的是两个人为角色争了几句，还是后来过同一个平台的配合？',
         [('选角色，听朋友说自己为什么老选 Eri 挺好玩', 'r'), ('过平台，记得我们后来什么时候会互相等等', 'b')], 'COOP CAST'),
        ('一起首次遇见飞船或反复一段甲板', '和朋友一块玩，你更想复盘第一次看到终关飞船，还是后来反复重打的甲板？',
         [('终关飞船，记得我们那时都没猜到后面画面', 'a'), ('那段甲板，最记得试了几回以后总算一起过', 't')], 'COOP LATE FINISH'),
        ('朋友先认出新增道具或自己注意到变身', '同屏时，一次是朋友认出 X 的新道具，一次是你先发现吃多了会换样子。哪次更想聊起来？',
         [('朋友认出道具，原来同一局他盯的是我没看到的地方', 'r'), ('自己发现变身，那次看清后第二遍还想试一下', 'i')], 'COOP X'),
    ]),
    ('下次想用怎样的节奏回去', '用实装菜单和关卡回顾复玩理由。', [
        ('单关反复或六关完整一回', '隔一阵想回《合金弹头 X》，你会点一张喜欢的图，还是从头把六关连一趟？',
         [('点一张，没空时也能再看一次最惦记的画面', 'a'), ('从头连起来，喜欢首关一路走到飞船的变化', 'f')], 'STEAM OPENING FINISH'),
        ('回试 X 道具或追自己成绩', '打完整套关卡以后，你最想重玩是为看看漏掉的道具动画，还是确认自己能不能再少续一次？',
         [('重看道具，想看看第一次只顾往前时错过了什么', 'i'), ('再少续一次，想知道现在整套能走得多稳', 't')], 'X SCORES'),
        ('回到沙地听原声或找旧搭档', '很久没打了。让你最容易开一局的是夜沙地的开场音乐，还是以前和你一起打的朋友？',
         [('开场音乐，一听就知道今天想从哪里开始', 'a'), ('老搭档，想看看还认不认得彼此的节奏', 'r')], 'OPENING COOP'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'METALSLUGXPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'MSX_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在独立 Steam Windows 本体玩过的任务与本地模式回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='metalslugxpc', title='合金弹头 X（METAL SLUG X）', game_ids=['steam-312610'],
              scope='2014 Windows Steam 独立版本，X 的六关、任务选择、两人本地合作、像素演出、拾取及计分。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 正式名 METAL SLUG X，SNK 简中采用“合金弹头X”。以 App ID 312610 与 XX、初代、二代和三代分隔。',
                               '只处理本体单人或同屏游戏、菜单和虚构动画。不写现实使用或精确刷分、打法，不绑定网络联机。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='合金弹头 X · Steam PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
