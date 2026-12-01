"""Dedicated questions for NBA 2K Playgrounds 2 on Windows, after server sunset."""

from question_authoring import SIGNALS

STORE = 'https://store.steampowered.com/app/726590/NBA_2K_Playgrounds_2/?l=schinese'
NEWS = 'https://steamcommunity.com/app/726590/allnews/'
LAUNCH = 'https://ir.take2games.com/static-files/46a2f54c-bcf5-4e5e-8ff5-93d647108170'
EXHIBITION = 'https://eip.gg/reviews/nba-2k-playgrounds-2-ps4-review/'


def source(key, title, url, supports, limits, kind='developer'):
    return dict(id=f'NBAPG2_{key}', title=title, url=url, supports=supports, limits=limits,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('PC', 'Steam 简中商店 · 中文名称、下架与本地 2 对 2', STORE,
           ['App 726590、Saber Interactive、Windows、简繁中文界面', '简中商品描述使用《NBA 2K 欢乐竞技场2》',
            '列出票面本地 2 对 2、三分赛和自定义比赛；2026-02-20 后不可购买'],
           '限已有且能打开的本体；原版英文商品名仍可作为检索。', 'official_store'),
    source('OFF', '2K 官方服务公告 · 下架后可用的四种离线玩法',
           'https://support.2k.com/hc/en-us/articles/33058906107667-2K-Online-Services-Status',
           ['2026-08-20 终止联机，离线表演赛、三分表演赛、NBA 赛季、球场编辑器保留'],
           '不以网络榜、在线赛、联网下载或任何额外付费内容作为题设。', 'official_support'),
    source('SEASON', '2K 发售公告 · 常规赛和季后赛', LAUNCH,
           ['原版单人 NBA Season 带一队参加常规赛和季后赛', '支持自定义赛事及 AI 比赛'],
           '使用已能打开的赛季。以实际有的本体球员选择为准。', 'official_product'),
    source('LEGENDS', '2K 发售公告 · 本体名单和招牌动作', LAUNCH,
           ['发售即含迈克尔·乔丹、科比·布莱恩特、加内特、塔图姆和朱利叶斯·欧文', '乔丹罚球线动画、乔治·格文指尖挑篮以及詹姆斯自抛接球'],
           '只用玩家当时已能使用的本地球员，不假定自动解锁。', 'official_product'),
    source('COURTS', '2K 发售公告 · 华盛顿、圣路易斯和首尔球场', LAUNCH,
           ['正篇首发含华盛顿特区、圣路易斯、首尔、澳大利亚等场地'],
           '只按当前本体表演赛已出现的场地选择，不要求旧奖励。', 'official_product'),
    source('UPDATE', 'Saber Steam 更新 · 火星、纽约地铁及夏洛特球场', NEWS,
           ['2019 年正式更新新增火星、纽约地铁和夏洛特全明星场', '部分旧场地和球场编辑部件正式加回'],
           '只取玩家本地已安装且当前能选的正式场地。'),
    source('HUD', 'Saber Steam 更新 · 局内出手条、电脑三分和赛后高亮', NEWS,
           ['PC 局内有投篮条和招牌动画；支持本地三分对电脑', '赛后各项表现最佳者标为黄色'],
           '只问游戏界面或本地对局，不引用现实技能练习。'),
    source('EDITOR', 'Saber 发布补丁 · PC 球场编辑器', NEWS,
           ['2019 年 3 月正式加入 Arena Editor；后续更新有更多装饰'],
           '只用可离线查看、编辑及保存的内置部件。'),
    source('EDITORPARTS', '内置球场编辑实录 · 地板、线条、篮架和装饰', 'https://vgr.com/nba-2k-playgrounds-2-court-editor-how-to-change-customize-courts/',
           ['可预览和保存多个球场', '可改篮架、地板、三分区、线、标志、观众、LED 横幅'],
           '只核对实机中展示的已有选项，不取卡包，不给操作键位。', 'firsthand_gameplay'),
    source('EXHIBIT', '本体实玩 · 表演赛时间、分数与限时选择', EXHIBITION,
           ['普通表演赛可设比赛时长或目标分、进攻倒计时、电脑难度、球以及本地局对手'],
           '同一正式游戏玩法与 2K PC 公告交叉核对，只取菜单和场景选项。', 'firsthand_gameplay'),
    source('THREE', '本体实玩 · 离线 1 对 1 三分和限时轮次', EXHIBITION,
           ['表演赛三分为一对一，比分决定该轮，有本地对战和电脑对手', '可见计时和排好的球架'],
           '只比较游戏模式、屏幕分数和可选球员。', 'firsthand_gameplay'),
    source('COUNT', '本体三分实录 · 本地对局的轮次选项',
           'https://www.trueachievements.com/a261735/sweat-and-tears-achievement',
           ['玩家记录可在本地三分设置一轮或两轮等轮次配置'],
           '只核对菜单确实有轮次设置，不采用成就刷法、花费或收益建议。', 'firsthand_gameplay'),
    source('SEASONUI', '本体实玩 · 选择 NBA 球队与本地赛季记录', EXHIBITION,
           ['赛季按西部或东部球队记进度、有赛季表；本地可双人共同玩'],
           '只引用被实际看到的模式及界面；多人指同一台本机。', 'firsthand_gameplay'),
    source('ATTR', '本体实玩 · 选人页可看三分、扣篮和体力', EXHIBITION,
           ['已可用球员有三分、两分、扣篮、移动和体力等区分', '名单列科比、乔丹、沙奎尔·奥尼尔'],
           '题面仅对已经能选的球员作比较。', 'firsthand_gameplay'),
    source('VIDEO', 'Windows 实机 · 二代卡通球员、比赛信息和本地场地',
           'https://www.youtube.com/watch?v=jlJK3PygRFk',
           ['PC 版比赛有卡通人物、现场赛分和不同球场'],
           '只采用能在本地模式重复看的游戏画面。', 'firsthand_gameplay'),
]


def scene(title, text, choices, keys, limit):
    return title, text, choices, keys.split(), limit


GROUPS = [
    ('这局表演赛想怎么开', '改变本地 2 对 2 的结束方式和电脑选项。', [
        scene('三分钟还是先到十五分', '今晚想打一小局。表演赛能设三分钟，也能选先到 15 分。你会怎么开？',
              [('三分钟，想知道这一局什么时候能收工', 'pace_flexible'), ('先到 15 分，想看看谁先拿到终点分', 'score_goal_attempt')],
              'PC EXHIBIT', '两种均是本体本地表演赛设置。'),
        scene('难度先留原样吗', '上一场在首尔赢得很轻松。下场还留同一球场，你会先提高电脑难度，还是留原设置？',
              [('难度调高一档，想打一次更接近的比赛', 'k'), ('留原设置，想试试换了队友会有什么变化', 'compare_available_setup')],
              'COURTS EXHIBIT', '第二项前提为已可更换己方本体球员。'),
        scene('进攻倒计时选哪档', '本地表演赛能改进攻倒计时。第一次和朋友搭档，你会把进攻时间调长一些吗？',
              [('多留一点，想让第一次搭档的人慢慢熟悉', 'pace_flexible'),
               ('留原来的，想让这一局继续保持刚才的节奏', 'h')],
              'PC EXHIBIT', '只选择本地对局的两种可用倒计时。'),
    ]),
    ('二对二和谁搭', '同屏配队、AI 对手和虚拟球员组合。', [
        scene('朋友坐同一台电脑前', '两个人都接上了手柄。表演赛要同队打电脑，还是分两边打一场？',
              [('同队，想看看我们会不会慢慢配合上', 'o'), ('分两边，想和朋友各带一组比个结果', 'k')],
              'PC EXHIBIT HUD', '先有两个可用的本地输入，按本体本地两种玩法。'),
        scene('先挑已拥有的第二人', '已经选了科比，只剩另一个位置。两张都能选，你更想补一个内线，还是选常玩的搭档？',
              [('补个内线，想看看两个人能不能做不同的事', 'systems_builder'), ('选常用搭档，想用这对熟悉的组合再打一局', 'g')],
              'LEGENDS ATTR EXHIBIT', '表演模式按本地已有名单；不指定购买球员。'),
        scene('两个人试场地', '想带同一对球员去试一个新场地。你会找朋友一起打电脑，还是自己先开一局？',
              [('一起打，想和对方同时看看新场是什么样', 'o'), ('自己开，想随时调整这场的选择', 'pace_flexible')],
              'PC EXHIBIT COURTS', '同一台 PC、两位本地玩家或单人对电脑。'),
    ]),
    ('三分赛想比哪一种结果', '真实的一对一、轮次、当场得分选择。', [
        scene('只比三分或打一场二对二', '手边有一局的时间。你会开三分表演赛比投篮，还是正常打一场二对二？',
              [('三分赛，想一局只盯着出手和得分', 'score_goal_attempt'), ('二对二，想打一场有队友配合的', 'o')],
              'OFF THREE PC', '两种均为继续开放的本地模式。'),
        scene('和朋友三分赛设置轮次', '同屏三分赛在设置里能改轮次。你今天更想一轮定结果，还是打多轮？',
              [('一轮，想先干脆地比一次', 'pace_flexible'), ('多轮，想看两边把一局打熟后会怎样', 't')],
              'THREE COUNT HUD', '只取本地三分表演赛设置，无榜单。'),
        scene('刚输一局三分赛', '刚在三分赛输给电脑。接下来想留同一个球员再来，还是换另一位的投篮条试试？',
              [('留着，想用同一个人再和上回比分对照', 't'), ('换人，想试试另一位出手条是什么感觉', 'compare_available_setup')],
              'THREE HUD ATTR', '球员均已经可选；三分电脑对局已能打开。'),
    ]),
    ('NBA 赛季要怎么接下去', '围绕队伍和常规赛进度决定今晚的比赛。', [
        scene('赛季开档先选球队', '只打算开一个 NBA 赛季档。你会先选自己熟悉的队，还是找一支从没带过的？',
              [('带熟悉的队，想看看它能不能走到季后赛', 'g'), ('挑新队，想认识游戏里的另一组人', 'w')],
              'SEASON SEASONUI', '只从本体 NBA Season 可选球队中选。'),
        scene('常规赛后两条路', '赛季进了季后赛。今晚还够一场，你想接着打季后赛，还是去表演赛换一对球员？',
              [('接季后赛，想把这支队走到最后', 'g'), ('打表演赛，想用赛季里没机会一起选的人', 'w')],
              'SEASON OFF ATTR', '两种本地模式分别独立，保留实际赛季进度。'),
        scene('看一下赛季表还是开打', '今天继续 NBA 赛季。你会先翻排名表，还是打开下一场？',
              [('先看排名，想知道连赢后球队到了哪儿', 'management_status_review'), ('先打下一场，想顺着上次的进度接着玩', 'stated_objective_progress')],
              'SEASON SEASONUI', '赛季表与下一战均为本体已经出现的入口。'),
    ]),
    ('选球员时先看哪里', '已拥有名单、球员特性及招牌动作。', [
        scene('看名字还是看三分属性', '三分表演赛还没确定人选。乔丹是你喜欢的，另一位的三分属性更高。你选哪个？',
              [('选乔丹，想用自己喜欢的球员比一场', 'r'), ('选三分高的，想看看这项在游戏里有多明显', 'compare_available_setup')],
              'LEGENDS THREE ATTR', '所选的两位已经存于玩家本地可用名单。'),
        scene('加内特和塔图姆出现在名单', '表演赛可以选加内特和塔图姆。你会按想看的球员搭阵，还是先对比游戏的扣篮和外线属性？',
              [('按想看的球员搭，想让两个熟面孔一起上场', 'r'), ('先看属性，希望两个人在场上各有所长', 'management_status_review')],
              'LEGENDS ATTR EXHIBIT', '表演赛本地可用球员组合，两人均已解锁。'),
        scene('场下两种出场画面', '给已经能用的欧文选外观。你会先保留熟悉的球衣，还是试试已有的另一件上衣？',
              [('留原球衣，看到他出场就能认出来', 'r'), ('试另一件，想看卡通角色换上会是什么样', 'creative_edit_trial')],
              'LEGENDS PC UPDATE', '只用已经能离线选的虚拟服装。'),
    ]),
    ('自己做一座球场', '用离线编辑器里真实的区域选择、预览与保存。', [
        scene('地板和篮架先改哪个', '球场编辑器刚开，你会先换全场地板，还是先从两边的篮架改起？',
              [('换地板，想先定下整场是什么样', 'a'), ('换篮架，想从会反复看见的细节开始', 'creative_workflow_plan')],
              'EDITOR EDITORPARTS OFF', '只用本地已可选的场地部件。'),
        scene('三分区和线条颜色', '自做球场的地板选好了。你下一步要把三分区做显眼一点，还是先试整场的线条？',
              [('先做三分区，想让最喜欢的那块好认', 'a'), ('先试线条，想看看全场的颜色搭不搭', 'creative_option_review')],
              'EDITOR EDITORPARTS', '仅使用游戏场地图案编辑。'),
        scene('改完是预览还是另做一张', '做完第一张球场。你会先在预览里多看一遍，还是去空槽做另一种风格？',
              [('先预览，想检查篮架和横幅放在一起是什么样', 'scene_inspection'), ('去空槽，想把第二种配色也做出来', 'creative_edit_trial')],
              'EDITOR EDITORPARTS', '已有第一张存档且确实留有一个空槽。'),
    ]),
    ('今晚想在哪块地板上打', '只比较已证实的本体或免费更新场地。', [
        scene('地铁和火星都亮了', '纽约地铁和火星都能开表演赛。今天你想在哪儿打？',
              [('去地铁，想在一眼就能认出来的城市场景里玩', 'r'), ('去火星，想看二对二放进奇怪的背景是什么样', 'i')],
              'UPDATE EXHIBIT OFF', '两张官方免费更新场地均已本地可选。'),
        scene('首尔球场和刚做的新场', '首尔球场是你常玩的。球场编辑器里也刚做完一张，今晚要用哪一张？',
              [('选首尔，想在熟悉的画面里把这一局打完', 'h'), ('选自己的，想看看刚做的设计进比赛是什么样', 'available_operation_trial')],
              'COURTS EDITOR EDITORPARTS EXHIBIT', '自建球场已保存并在当前本地表演赛可用。'),
        scene('夏洛特全明星还是华盛顿', '表演赛选场时，夏洛特全明星和华盛顿特区都能点。你会先去哪里？',
              [('夏洛特，想看看游戏怎么摆全明星的场子', 'a'), ('华盛顿，想回到更熟的街球场景', 'r')],
              'UPDATE COURTS EXHIBIT', '只用当时已经可选择的正式场地。'),
    ]),
    ('对局里先看哪一条', '真实可见的出手、计分和赛后标记。', [
        scene('结算页有好几栏', '表演赛打完，结算页把单项最好的人标黄。你先看总分，还是找自己亮了哪一项？',
              [('先看总分，想先知道两边差多少', 'score_goal_attempt'), ('先找标黄项，想看看自己这场做成了什么', 'management_status_review')],
              'HUD EXHIBIT', '以 PC 本体真实结算为准。'),
        scene('两个画面来回看', '同一场里已经见过动态机位。你更想用现在这个跟球的画面，还是切另一个看看？',
              [('保持现在的，想跟着持球那个人看完整轮', 'h'), ('切一个，想看看没有拿球的人在画面哪里', 'navigation_information_review')],
              'EXHIBIT VIDEO', '只用已可切换的游戏机位，无系统外操作。'),
        scene('换了球员投篮条不一样', '刚换了一名已可用的球员，投篮条看着不一样。你会留他再打一场，还是回选人页看看属性？',
              [('留着打一场，想从这一局熟悉他', 't'), ('看属性，想对照屏幕上显示的差异', 'game_reference_first')],
              'HUD ATTR EXHIBIT', '只讨论游戏的出手条与角色属性。'),
    ]),
    ('记得哪一种同屏', '回顾实际参加过的本地模式和同屏选择。', [
        scene('第一次同队打电脑', '和朋友打过同屏二对二。你先记得互相传球的那几次，还是最后比分？',
              [('互相传球，记得我们终于接上了', 'o'), ('最后比分，差一点赢的那局记到现在', 'k')],
              'PC EXHIBIT', '回顾玩家实际打过的本地双人对电脑。'),
        scene('两边分开后的最后一投', '你和朋友分两边打过。想重玩是因为那次最后一投挺有意思，还是想用两组新球员再试？',
              [('最后一投，想再找一局那种紧张感', 'f'), ('换人再打，想看看新角色搭起来怎样', 'w')],
              'EXHIBIT ATTR', '只回顾个人实际同屏比赛。'),
        scene('同屏三分的计分牌', '和朋友比过三分球后，你更容易想起最后一轮比分，还是你们选了同一个喜欢的明星？',
              [('最后一轮比分，记得我们就差一点', 'k'), ('选的明星，名字一出来我们就都想用', 'r')],
              'THREE LEGENDS', '两人实际选过可用的本地球员，若无相同喜好可换题。'),
    ]),
    ('记得哪座球场', '从官方街场和自己的设计寻找难忘的画面。', [
        scene('火星球场开过一场', '玩过火星球场。你回头最想看的是场边的火星画面，还是队里那位球员在那里出场？',
              [('火星画面，想不到会在这种背景下打球', 'a'), ('那位球员，想到他站在这个地方就觉得好玩', 'r')],
              'UPDATE LEGENDS EXHIBIT', '仅回顾已体验的正式免费场地。'),
        scene('地铁和首尔留下不同印象', '见过纽约地铁和首尔。你更记得前者的场景，还是在首尔那一场发生的事？',
              [('纽约地铁，看到场景就知道是哪张图', 'a'), ('首尔那场，景色会把那局比分和队友一起想起来', 's')],
              'COURTS UPDATE EXHIBIT', '两场都是玩家实际曾进入的本地场地。'),
        scene('编辑器出来以后头一局', '你用过自己做的场。哪一刻最有意思，预览里看到做完的地板，还是两边球员真的站上去？',
              [('预览里看见地板，那时图案才终于配好了', 'creative_option_review'),
               ('实际开局，自己的球场第一次有人在上面打', 'f')],
              'EDITOR EDITORPARTS EXHIBIT', '本地已有球场在表演赛成功使用。'),
    ]),
    ('经典球员留下的瞬间', '回顾本体卡通外观、招牌动作和名单体验。', [
        scene('过目不忘的乔丹招牌动画', '见过乔丹的罚球线扣篮之后，你记得更清楚的是那个动画，还是他进球后的分差？',
              [('那个动作，认得出来只看背影也知道是谁', 'a'), ('分差，记得它正好把这局拉近了', 'k')],
              'LEGENDS HUD', '回顾实际见过的游戏动作，不涉及模仿或键位。'),
        scene('以前的球员和现在的队友', '本地表演赛里配过两代 NBA 球员。更难忘的是看到阵容组合那刻，还是两个人第一次合力得分？',
              [('看到阵容，真人时代不同，游戏里终于能一起打', 'r'), ('合力得分，打起来以后才觉得这组搭得上', 'o')],
              'LEGENDS PC EXHIBIT', '描述实际选出并使用的游戏球员。'),
        scene('记住球员的方式', '回想一个经常选的球员。更记得的是他在卡通出场时的外形，还是结算页常亮起哪一项？',
              [('出场外形，一眼就认得出来', 'a'), ('结算那一项，看到那栏就会想到他', 'management_status_review')],
              'LEGENDS HUD VIDEO', '只取本体球员与本人曾见过的结果。'),
    ]),
    ('为什么再开一局', '回顾 NBA 赛季、表演赛和本地三分的不同动机。', [
        scene('NBA 赛季打到了季后赛', '带一队打进季后赛时，更让你想接着玩的，是已经熟悉的搭档，还是遇到另一组对手？',
              [('熟悉的搭档，想看看这对能打到哪里', 'g'), ('新的对手，想知道下一轮会打成什么样', 'w')],
              'SEASON SEASONUI', '玩家确实进入过本体 NBA 季后赛。'),
        scene('从快结束一局到再打一局', '试过计时局也试过先到指定分数的表演赛。哪个更让你愿意接着再开？',
              [('计时局，知道能留出一小段时间再玩', 'pace_flexible'), ('目标分，喜欢越接近结束分越紧张', 'f')],
              'EXHIBIT PC', '回顾自己实际试过的本地赛事配置。'),
        scene('三分和赛季之间选一个晚上', '过了一阵再回游戏。更想重开的，是三分快速比一轮，还是 NBA 赛季的下一场？',
              [('三分，想看今天出手的得分', 'score_goal_attempt'), ('赛季，想接着打那支已经熟悉的队', 'g')],
              'OFF THREE SEASON', '以本地已可开的三分和已有赛季存档为准。'),
    ]),
]


def make_slot(number, group):
    name, purpose, scenes = group
    slot_id = f'NBAPG2PC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        title, text, options, source_keys, limit = row
        offset = (number + index - 1) % len(options)
        ordered = options[offset:] + options[:offset]
        variants.append(dict(id=f'{slot_id}.{key}', scene=title, text=text,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'NBAPG2_{source_key}' for source_key in source_keys], modes=[],
                             options=[dict(id=chr(65 + i), label=label, signal=SIGNALS.get(signal, signal))
                                      for i, (label, signal) in enumerate(ordered)],
                             design_purpose=purpose, interpretation_boundary=limit))
    return dict(id=slot_id, number=number, scene=name, variants=variants)


PACKS = [dict(id='nba2kplaygrounds2pc', title='NBA 2K 欢乐竞技场2', game_ids=['steam-726590'],
              scope='Windows 已有本体的离线表演赛、三分表演赛、NBA 赛季及球场编辑，包含已实装的免费场地。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 标记 2026-02-20 下架、2026-08-20 关闭正式联机。题目只用 2K 明确列出的四种离线模式。',
                               '游戏自带简体、繁体中文界面。作品的简中商店描述称《NBA 2K 欢乐竞技场2》。',
                               '12 道专属题、4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='NBA 2K 欢乐竞技场2 · PC 本地模式', initial_variants={})],
              slots=[make_slot(number, group) for number, group in enumerate(GROUPS, 1)])]
