"""Retro Drive: Revamped, Steam desktop full game."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/2142380/Retro_Drive_Revamped/'
DEMO = 'https://store.steampowered.com/app/2771530/'
ACH = 'https://truesteamachievements.com/game/Retro-Drive-Revamped/achievements'


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'RDR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('NAME', 'Retro Drive Studio · Steam 官方简中和发行日期', f'{STEAM}?l=schinese',
           '简中《复古驱动器 改头换面》，Steam 2142380 于 2026-03-27 正式发行，原生 Windows，简中界面和字幕。',
           '独立试用品 App 2771530 的关卡和排行范围不同。'),
    source('BASE', 'Retro Drive Studio · 英文正式版产品页', STEAM,
           '英文 Retro Drive: Revamped，Retropolis、单人计时关、按局内点数开车，配色与合成波原声均为本体。',
           '本体原声与单独购买的原声文件、电影素材包区分。'),
    source('STORY', 'Retro Drive Studio · 放学故事、改版关卡及录影带',
           'https://www.retrodrivestudio.com/retro-drive-revamped',
           '主角放学被留下、朋友已去聚会；Revamped PC 改版含十个重制关卡、重制镜头和可收集 VHS。',
           '工作室该页的 Coming soon 是旧资料，当前发售状态用 Steam。'),
    source('DEMO', 'Retro Drive Studio · 首些关卡和设置与本体对应', DEMO,
           '独立试玩三关含教程和两台本体车，试玩设置和这几关的机制来自本体。三颗星的进度、车库点数、剧情是共享设计。',
           '玩法可交叉确认；试玩榜和完整版本榜独立，不要求参加。'),
    source('PLAY', '正式版 Windows · 发行日独立实机', 'https://www.youtube.com/watch?v=SSGW3E2etg0',
           '2026-03-27 正式 PC 的单人关卡、车库和霓虹城市场景。',
           '只用摄录和商店交叉出现的虚构项目。', 'firsthand'),
    source('LAYOUT', 'PC 试玩亲玩 · 地图、着色、点数、图形选项',
           'https://gertlushgaming.co.uk/retro-drive-revamped-demo-review-steam/',
           '亲玩核对地图选关、教程弹窗、车库换色、点唱机、画面扫描线、窗口模式及结果三颗星。',
           '正式题只用产品页已证实同版设置和对应共用关卡；不沿用试玩所有限制。', 'firsthand'),
    source('GHOST', 'PC 亲玩 · 重试影子和可收集录影带',
           'https://www.thesixthaxis.com/2023/11/06/retro-drive-revamped-review/',
           'PC 亲玩记录重复一局可见自己的最佳成绩影子、会遇到 VHS，以及各种不同车的外形。',
           '较早 PC 样本；影子题注明上次最好可见，玩家可按经历换题。', 'firsthand'),
    source('REWARDS', 'Steam App 2142380 开发者成就条目镜像', ACH,
           '着色 Lazer Neon、五车 Engine Hearts、十关三星 Overdriven、全录影带 Silver Screen Collectin、点唱机 Resonated。',
           '开发者成就数据采用镜像；仅按明确的名称和条件，不拿成就名当正式关名。'),
    source('STAGES', 'Steam App 2142380 原版成就 · 第一至第十关', ACH,
           '第一关完成给 Reseda Boulevard、第七关完成给 Netrunner、第十关完成给 Redline；可通完全部正式本体。',
           '中文题以可核的关号区分，成就英文大写沿用数据。'),
    source('MUSIC', 'Retro Drive Studio · 本体使用的合成波乐手', STEAM,
           '本体曲库包括 Neon Nox、New Arcades、Fantom ’87、Michael Oakley、Sunglasses Kid 等。',
           '只听游戏内自己已开放的曲目，无独立 OST 购买条件。'),
    source('DLC', 'Retro Drive Studio · 独立 Cinematic Pack 素材',
           'https://store.steampowered.com/app/2638360/Retro_Drive_Cinematic_Pack/',
           '独立包内容是插画、截图、视频壁纸及录影带图，没有作为另一组基础关卡。',
           '照片素材和本体里能捡的 VHS 分开。'),
]


GROUPS = [
    ('Retropolis 打开地图后先去哪', '用真实教程、选关及录影带支线。', [
        ('教程弹窗没看细', '地图上还能开教程，第一关也能进。你回去看弹窗，还是先跑一局第一关？',
         [('回教程，想记住游戏画面的几条提示', 'navigation_information_review'), ('去第一关，想进城里看完整的一段', 'w')], 'DEMO LAYOUT PLAY'),
        ('第二关初开或第一关升星', '第二关刚开放，第一关还只有一星。你继续剧情，还是先回去升星？',
         [('去第二关，想知道主角离朋友还有多远', 's'), ('回第一关，想在熟悉的一段里多拿一星', 't')], 'DEMO STAGES'),
        ('回地图找带还是进下一关', '知道一个旧关有漏掉的 VHS。你先回去找，还是点开已经亮起来的新关？',
         [('回旧关，想把这盘带收起来', 'c'), ('去新关，想先知道这里的夜景长什么样', 'w')], 'STORY LAYOUT'),
    ]),
    ('三星的部分要不要再走一遍', '单人计时、关号和成绩提示。', [
        ('第八关离三星差一点', '第八关离三星差一点。你想马上重试，还是把晚上的时间留给已解锁的下一关？',
         [('重试，刚才那次只差一点想接着练', 't'), ('去下一关，想知道每一段有多不同', 'w')], 'BASE STAGES REWARDS'),
        ('最佳影子出现时注意哪边', '旧关能看见自己最好一局的影子。你留意它领先多少，还是只盯现在这轮的星级？',
         [('看影子，想把现在和那次跑的时间对上', 'game_recording'), ('看星级，想先安稳把这一轮做完', 't')], 'GHOST DEMO'),
        ('只补一个三星', '想补一次三星。你回去把最熟的一关打好，还是挑战快达到目标的另一关？',
         [('回熟关，想顺手完成一段再收工', 'pace_flexible'), ('去快达标的那关，想试出刚才差的时间', 't')], 'REWARDS DEMO'),
    ]),
    ('车库只改一次', '点数、车身色和已开的车型。', [
        ('用已有点数开车或留着', '比赛攒的点数够开一辆车。你现在开一辆试，还是先留着等更想要的车？',
         [('现在开，想看换车后同一个关玩起来怎样', 'i'), ('留点数，想等到最想要的那辆也能选', 'c')], 'BASE DEMO REWARDS'),
        ('给车选对比色或沿用', '车库里换过颜色。再进霓虹街区前，你换成更显眼的颜色，还是留原样？',
         [('换颜色，想在霓虹灯底下认出自己的车', 'a'), ('留原样，已经习惯这台车本来的样子', 'r')], 'BASE LAYOUT REWARDS'),
        ('刚开一辆在哪试', '刚解锁一辆车。你先带去跑一段熟悉的关，还是开去还没过的新关？',
         [('跑熟关，差一点就能认出新旧车的区别', 'game_recording'), ('开去新关，这回想让场地和车都换一换', 'i')], 'BASE LAYOUT REWARDS'),
    ]),
    ('录像带要不要回去捡', '本体收藏和单关计时的冲突。', [
        ('一眼只看见磁带或终点时间', '明明快到三星时限，你又看见一盘没拿过的 VHS。你想捡带，还是保这轮计时？',
         [('去捡，以后想得起这一盘从哪找到', 'c'), ('先过计时，想留住这轮已经跑出的表现', 't')], 'STORY REWARDS DEMO'),
        ('全收集前缺一盘', '大部分带子都收过了。你回残缺的那关找最后一盘，还是继续玩现在的剧情？',
         [('回去找，想把全收集那项做完', 'c'), ('接剧情，眼下更想看主角到哪里了', 's')], 'STORY REWARDS'),
        ('拾到时看提示或先完成', '第一次拾到新带，屏幕跳出了提示。你更想留意上面是什么，还是先把这一局打完？',
         [('看提示，想认出这盘带是不是个电影梗', 'i'), ('先打完，想看拿带这回用了多长时间', 'game_recording')], 'GHOST STORY'),
    ]),
    ('点唱机这回怎么用', '只听自己已开的本体音乐。', [
        ('开点唱机或下一关', '刚跑完一段，脑子还在响刚才那首。你去点唱机听，还是直接进下一段？',
         [('去点唱机，想单独听清这一曲', 'a'), ('进下一段，想让剧情和歌一起往下走', 's')], 'LAYOUT REWARDS MUSIC'),
        ('已开放的两位乐手', '点唱机里 Neon Nox 和 New Arcades 的曲子都能放。你先找熟歌，还是试没单独听过的？',
         [('找熟歌，开头响起来就想起以前的关', 'r'), ('试新的一首，想知道少了赛道画面听起来怎样', 'i')], 'MUSIC LAYOUT'),
        ('花一点时间玩配色还是听本体歌曲', '进游戏后还不想跑关。你先在车库试配色，还是打开点唱机听歌？',
         [('试配色，想知道今晚的车要是什么样', 'creative_edit_trial'), ('打开点唱机，先把刚解锁的歌听一回', 'a')], 'LAYOUT BASE REWARDS'),
    ]),
    ('让霓虹画面更像自己想看的', 'PC 的具体选项和可用设备。', [
        ('扫描线开关', '霓虹关卡的画面设置有扫描线。你打开要老电视的感觉，还是关掉看干净画面？',
         [('打开，觉得和录像带的感觉配得上', 'a'), ('关掉，想更直接地看时间和车的位置', 'navigation_information_review')], 'DEMO LAYOUT STORY'),
        ('窗口或全屏', '准备开 Retropolis 的今晚第一关。你用窗口，还是设全屏只看这块画面？',
         [('用窗口，想按自己现在的屏幕用法来', 'pace_flexible'), ('用全屏，想让霓虹街道铺满眼前', 'a')], 'DEMO LAYOUT BASE'),
        ('键盘与手柄都已接好', '原版 PC 键盘和手柄都能玩。两种都用过，这轮你想换手柄，还是留键盘？',
         [('换手柄，想再试一次街机那种手感', 'i'), ('留键盘，想用自己练熟的操作继续', 't')], 'STORY BASE'),
    ]),
    ('这一局先拿什么进度', '流程、点数球和任务评级的游戏内取舍。', [
        ('点数球与三星', '还差点数解锁新车，熟关又快达到三星。下一次回去，你先追时间还是多收点数？',
         [('追时间，想把上一回的成绩推过三星线', 't'), ('多收点数，想让车库再亮一辆车', 'g')], 'DEMO LAYOUT REWARDS'),
        ('重跑旧段或先开车库', '旧关刚攒够开下一辆车的点数。你先去车库看看，还是用原车再跑一局？',
         [('先进车库，想知道刚刚开的车长什么样', 'c'), ('多跑一局，想用同一台车把现在的手感练熟', 't')], 'BASE LAYOUT'),
        ('三星够了把注意力放在哪', '一段首拿三星。你继续挑战下个已开的关，还是回这段补漏过的 VHS？',
         [('去下一关，喜欢连着打通几条路', 'f'), ('回这段，想把成绩之外的东西也收齐', 'c')], 'DEMO STORY REWARDS'),
    ]),
    ('通到本体后半先做哪项', '十关正式版的独立成就进度。', [
        ('第七关的未完进度和已过的早期关', '已玩到第七关，前几关还有低星。你先完成第七关，还是回去补一些星？',
         [('先完成第七关，想知道这段故事往哪接', 's'), ('先补星，早期开过的几关想多留一点进度', 'c')], 'STAGES DEMO REWARDS'),
        ('末段已经能进', '到第十关门口，车库也有几台可用。你走完终章，还是先挑之前没常用的车再试一小关？',
         [('先走完，想看看追上朋友的故事怎么结束', 's'), ('试别的车，还想看看同一个街区能不能换种感觉', 'i')], 'STAGES STORY BASE'),
        ('看完片尾手上的进度', '跑到游戏片尾了。你愿意看完制作名单，还是稍后回地图继续补三星？',
         [('看完名单，这一路的画面和音乐值得再听一会', 'a'), ('回地图，最想先把差一点的进度抹平', 'c')], 'REWARDS STAGES'),
    ]),
    ('主角后来在赶什么', '剧情开头、各关过场与结尾体验。', [
        ('放学被留下和开进夜色', '提起开场，你先想起朋友已经去了聚会，还是主角第一次开进霓虹街？',
         [('朋友去聚会，突然明白他为什么总是着急', 's'), ('霓虹街，画面一亮主角的夜晚就要开始了', 'a')], 'STORY BASE'),
        ('静态画面与录像机效果', '剧情里更忘不掉的是停下来的人物画面，还是过场上的录像机效果？',
         [('人物画面，走到后面还会想起他们说过什么', 's'), ('录像机效果，画面一变就认出游戏的味道', 'a')], 'LAYOUT STORY'),
        ('第一关完成或第十关结束', '想起主角一路追朋友，最清楚的是第一关完成，还是第十关结束？',
         [('第一关，才开始懂这游戏想让我往哪去', 'w'), ('第十关，第一次觉得自己把这一夜玩完了', 'f')], 'STORY STAGES'),
    ]),
    ('作为收藏记着什么', '车身、录影带和全局里程碑的体验。', [
        ('第一盘带还是第一辆新车', '最记得第一盘 VHS 弹到屏幕上，还是点数终于够开第一辆新车？',
         [('VHS，平常只顾计时，那次突然注意到还有东西收', 'c'), ('新车，想得起每趟一点点攒过来的时候', 'g')], 'STORY REWARDS DEMO'),
        ('五车和十关三星', '你更愿意留下哪一种完成记录？车库五辆车全开，还是十关三星达标？',
         [('五辆车，常用和不常用的都能摆在眼前', 'c'), ('十关三星，每段最好成绩都有一份记录', 't')], 'REWARDS'),
        ('配色后重回赛道', '车库换色后最想记住的是选颜色时的画面，还是第一次带新颜色进关？',
         [('在车库挑，好几种颜色摆在一起我才选中它', 'creative_edit_trial'), ('进关，只有碰见那段霓虹灯才发现颜色有意思', 'a')], 'BASE LAYOUT REWARDS'),
    ]),
    ('成绩里哪些细节还在', '评级、影子和十关成就的不同回望。', [
        ('末段名次或首度跨星', '想起过关那天，你先记得 Redline 到手，还是第一回从两星打到三星？',
         [('Redline，十关差距很大，最清楚后来一路推进过来', 'f'), ('第一颗新的三星，那段从原来卡住到跑完有个明显变化', 't')], 'STAGES DEMO REWARDS'),
        ('自己影子与分数结算', '重玩过的关里，你更认得那辆自己最好成绩的影车，还是完赛亮起来的星？',
         [('影车，可以在同一张画面看两次自己的变化', 'game_recording'), ('亮星，原来最在意的是能不能把一个目标接完', 'f')], 'GHOST DEMO'),
        ('初次地图铺开或补成就', '玩到后段，回想这作最有收获的是地图多开了几关，还是回去补成就？',
         [('多开几关，喜欢城市里不断亮出下一段', 'w'), ('补成就，顺着以前没做完的地方挨个补齐', 'c')], 'LAYOUT STAGES'),
    ]),
    ('带走的声画', '本体的合成波、图形风格和角色意象。', [
        ('同一首歌的两个画面', '离开游戏后又想到一首曲子。你脑子里出现的是点唱机，还是车穿过霓虹那一幕？',
         [('点唱机，记得第一次单独把它听完', 'a'), ('霓虹车道，觉得那声音本来就和画面在一起', 'r')], 'LAYOUT MUSIC BASE'),
        ('复古外形还是纸面式过场', '这作的八十年代感，你更容易从车的轮廓认出来，还是看到人物过场才想起来？',
         [('车的轮廓，几辆一出现就知道是这个世界', 'a'), ('人物过场，因为主角的故事确实像那段氛围', 's')], 'BASE STORY LAYOUT'),
        ('星级屏幕还是最后一段音乐', '打完一晚后真有印象的是哪一刻？成绩页刚跳出三星，还是这晚最后一段的合成波？',
         [('三星，知道几次重来最后留了个结果', 't'), ('最后一段歌，画面结束了旋律还在脑子里', 'a')], 'REWARDS BASE MUSIC'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'RDRS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'RDR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=opt, signal=SIGNALS.get(sig, sig))
                     for i, (opt, sig) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary='以本人玩过的 Steam《复古驱动器 改头换面》本体和当时已开放内容为准。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id='retrodriverevampedsteam', title='复古驱动器 改头换面', game_ids=['steam-2142380'],
    scope='2026-03-27 原生 Steam Windows 正式本体的 Retropolis 单人关卡、车库、VHS 与点唱机。',
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        'Steam 简中官方名《复古驱动器 改头换面》，英文 Retro Drive: Revamped，搜索别名常省副标题分隔或写 Retro Drive Revamped。',
        'Steam 正式本体 App 2142380；试玩 2771530 只含前三项试玩内容及独立榜，2020–21 手游、曲包、Cinematic Pack 均分列。',
        '采游戏关卡、配色和计时回忆，题面无现实危险行驶、执法规避要求，也不依赖在线成绩。',
    ],
    modes=[dict(id='default', label='复古驱动器 改头换面 · Steam Windows', initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
