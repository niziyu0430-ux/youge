"""Forza Motorsport (2023), PC base game after Updates 6 and 21."""
from question_authoring import pack, question, source


CUP = 'FMOT255_CUP'
MODES = 'FMOT255_MODES'
BUILD = 'FMOT255_BUILD'
CAREER = 'FMOT255_CAREER'
TRACK = 'FMOT255_TRACK'
SOURCES = [
    source(CUP, 'Turn 10：Builders Cup 生涯介绍', 'https://forza.net/news/forza-motorsport-builders-cup',
           'developer_feature', '开放练习和分段反馈|生涯可选发车位置和 AI 难度|赛轮积分及游戏内进站界面',
           '升级条件使用后续 Update 6，本资料不证明赛道、奖励或固定赛事一定可用。'),
    source(MODES, 'Forza Support：Forza Motorsport（2023）快速入门',
           'https://support.forza.net/hc/en-us/articles/21424324412051-Forza-Motorsport-Quick-Start-Guide',
           'developer_manual', '枫叶谷与箱根的新手体验|自由赛、私人房间的规则和自定义时段|Rivals、分段计分和跳过本圈'),
    source(BUILD, 'Turn 10：Update 6 车辆进度和涂装编辑器',
           'https://forza.net/news/forza-motorsport-update-6', 'official_patch_notes',
           '取消升级部件车级限制|车点随车辆成长，亦可用游戏币兑换|涂装可切换预览光线',
           '升级仅用游戏内显示条件；题目不用真实驾驶建议、固定兑换率或暂时活动。'),
    source(CAREER, 'Turn 10：Update 21 与 Champions Cup',
           'https://forza.net/news/forza-motorsport-update-21-release-notes', 'official_patch_notes',
           '新增永久生涯 Champions Cup|此前精选巡回可重玩|开放类别 Rivals|私人赛可手动排发车位'),
    source(TRACK, 'Turn 10：Update 20 与藤见街道',
           'https://forza.net/news/forza-motorsport-update-20-release-notes', 'official_patch_notes',
           '藤见街道上线|公共大厅投票决定下一条赛道|开放走赛道、漂移两种聚会',
           '不要求任何已结束的周年临时奖励，题面只问玩家记得的场景。'),
]
for record in SOURCES:
    record['checked_at'] = '2026-12-01'


def slot(number, descriptor, purpose, first, second, third):
    text, labels, signals, reference = first
    alt_text, alt_labels, alt_signals, alt_reference = second
    last_text, last_labels, last_signals, last_reference = third
    alt = (alt_text, alt_labels, alt_signals)
    result = question(number, descriptor, text, labels, signals, purpose, reference, alt)
    result['variants'][1]['source_ids'] = alt_reference.split()
    last = question(number, descriptor, last_text, last_labels, last_signals, purpose,
                    last_reference, alt)['variants'][0]
    last.update(key='ALT2', scene=descriptor+'的第三个场景')
    result['variants'].append(last)
    return result


QUESTIONS = [
    slot(1, '开放练习还剩一圈', '区别熟悉车辆、使用分段反馈和直接参加生涯下一步。',
        ('Builders Cup 开放练习的目标已经完成。还有空再跑一圈，也能去排发车位。你先点哪边？',
         '再跑一圈，专门看分段掉得最多的地方|结束练习，去设这场的发车位', 'practice_seeker stated_objective_progress', CUP+' '+MODES),
        ('第一次用这辆车跑生涯，练习目标已显示。你想怎么用头两圈？',
         '第一圈看赛道，第二圈再盯分段|从第一圈就拿目标时间来对照', 'scene_inspection score_goal_attempt', CUP),
        ('练习时车已经换过配件，赛道是原先那条。你会留意什么？',
         '跑完看看每段反馈，试这套新搭配|先不追分段，照平时跑，熟一熟这一辆', 'try_available_setup practice_seeker', CUP+' '+BUILD)),
    slot(2, '发车排多靠后', '根据游戏内队列难度和奖励取舍，不假定获胜。',
        ('生涯让你选发车位。靠前好守位置，靠后奖励预览更高。你选哪里？',
         '从靠前的位置发车，给这场稳一点的开头|从中后排出发，试试自己能追到哪', 'compare_available_setup score_goal_attempt', CUP),
        ('下一站没跑熟。发车位和 AI 难度都能调，但你只想先动一项。你改什么？',
         '先往前挪几个发车位，AI 难度照旧|保留现在的发车位，把 AI 难度调低一点', 'available_operation_trial environment_setting_options_review', CUP),
        ('又要跑一场熟悉的生涯赛。你既能沿用上次发车位，也能往后排。你怎么选？',
         '沿用上次位置，正好能对比自己的两场表现|把发车位往后移，试试能不能追得更多', 'simulation_process_recording score_goal_attempt', CUP)),
    slot(3, '车点先花在哪', '问真实升级预算是否马上用、少改或留给成长。',
        ('新版升级菜单里，车点少一点，游戏币却够补齐。你怎么做？',
         '用游戏币换车点，今晚就装上想试的部件|先跑几场攒车点，把金币留给以后买车', 'purchase_available_upgrade growth_keeper', BUILD),
        ('一辆刚入库的车能直接选多种部件。你想先怎么配？',
         '只装一件，跑一圈看看有多大变化|先装好准备使用的一整套，再一起试', 'try_action_variant build_alchemist', BUILD+' '+CUP),
        ('赛后又拿到车点。想继续用这一辆，也看上了展厅另一辆。先做哪件？',
         '把现有车往自己喜欢的方向再改一步|进展厅先看另一辆能参加哪些适用活动', 'build_alchemist objective_requirement_review', BUILD+' '+MODES)),
    slot(4, '自由比赛怎么设', '支持规则和视觉偏好的不同自建赛事目标。',
        ('自由比赛选好了车和线。你只打算跑一小会儿。赛事规则怎么开？',
         '少设一些限制，先按自己舒服的节奏跑|开带处罚的规则，完整试一次比赛流程', 'pace_flexible score_goal_attempt', MODES),
        ('同一条赛道能设白天或夜晚。你想先开哪一张？',
         '用熟悉的白天设置，比较这辆车和上次的区别|换夜晚，先看看同一条线变成什么样', 'simulation_process_observation scene_inspection', MODES+' '+CUP),
        ('进自由比赛前，圈数还没定。你更想开哪种？',
         '开几圈短赛，给自己留出换车再试的时间|开较长的一场，按一路到终点的节奏跑完', 'try_action_variant stated_objective_progress', MODES)),
    slot(5, '计时圈下一圈要做什么', '让计时的分段、榜单目标和换车选择对应不同取向。',
        ('Rivals 这一圈已经比目标慢。菜单里能跳过本圈，也能跑完。你怎么选？',
         '跳过本圈，再开一圈完整冲目标|继续跑完，把后半段平常不熟的地方练一下', 'score_goal_attempt practice_seeker', MODES),
        ('计时模式里，车和赛道都熟了，成绩停在差不多的地方。下一次先改什么？',
         '保留车，专门看最慢的一段能不能压下来|换同级别另一辆车，看看分段会有什么变化', 'practice_seeker try_action_variant', MODES+' '+CAREER),
        ('在计时里排进了自己想要的位置。你还有时间多开一趟。接下来呢？',
         '把榜上目标再提一点，继续挑战这个组合|换别的线路，看看还没跑过的布局', 'rank_worker w', MODES)),
    slot(6, '涂装做好后看哪儿', '让同一编辑器中对照视图、创作和保留旧设计都有真实操作。',
        ('涂装已经做到最后一笔。编辑器可以换光线预览。你先怎么检查？',
         '切不同光线，看看字和底色还分不分得清|转着看车身，把自己最在意的一侧再摆好', 'scene_inspection style_director', BUILD),
        ('有一辆车准备进生涯，现在还是你以前做的涂装。你想怎么处理？',
         '带着这一身直接进比赛，保留熟悉的外观|先回编辑器，做一个这场想用的版本', 'cozy_resident style_director', BUILD+' '+CUP),
        ('在展厅挑了好久，终于买到这辆车。今晚只剩半小时。你先去哪里？',
         '在涂装编辑器把刚买的车做成自己的样子|开自由比赛，先用原来的样子跑一场', 'style_director try_available_setup', BUILD+' '+MODES)),
    slot(7, '开一局好友赛', '同一组也给只玩原生单人的玩家换题，选项不依赖社交经历。',
        ('你在私人房间做房主。几个人想用同等级车，也有人想各开各的。你先设什么？',
         '锁定一个共同等级，方便同场比较|放开车型选择，让大家带喜欢的车来', 'compare_available_setup social_spark', MODES),
        ('参加过开放大厅，下一条赛道正在投票。菜单里有熟悉的藤见街道，也有你没跑过的。你投哪边？',
         '投藤见街道，想重跑自己熟悉的整段|投另一条，跟着这一房的人试试新地方', 'practice_seeker w', TRACK),
        ('自由赛里，这辆车可以再走同一布局，也能换同赛道另一布局。你选哪边？',
         '保留旧布局，看看能不能比前一轮熟一点|改用另一布局，认识原来没跑到的部分', 'practice_seeker w', MODES)),
    slot(8, '生涯下一站继续同一辆吗', '真实生涯赛事和可选短局影响下一次计划。',
        ('一组 Builders Cup 刚结束，下一站也能继续玩。你先做什么？',
         '看赛轮积分，继续把这组跑完|暂时去改车，想先试另一种配置的感觉', 'quest_progress_review build_alchemist', CUP+' '+BUILD),
        ('生涯菜单里，你的 Builders Cup 还有进度，Champions Cup 也出现了。今晚去哪？',
         '继续原来那一组，把它做完|点新杯赛进去，看看头一类车和赛道', 'stated_objective_progress w', CAREER+' '+CUP),
        ('你要拿新配好的车出门。自由赛能试，计时也有同一级别。先开哪个？',
         '自由赛，看车和其他车同场感觉怎样|计时，先拿出一圈能和之前比的成绩', 'try_available_setup simulation_process_recording', MODES+' '+BUILD)),
    slot(9, '最记得哪次带车比赛', '回忆该作开场实景、生涯升级和比赛界面的反馈。',
        ('还记得开头那段枫叶谷体验的话，最早让你想多跑几圈的是什么？',
         '用 E-Ray 跑时，每段分数会在画面上跳出来|枫叶谷这条线本身，就想换视角多跑一遍', 'feedback_engine scene_inspection', MODES+' '+CUP),
        ('回想你一直用同一辆车跑 Builders Cup。哪种变化最能让你记住它？',
         '每几场多拿到能用来改车的车点|换上一个新部件以后，手里那一圈不一样了', 'growth_keeper feedback_engine', CUP+' '+BUILD),
        ('想起一场箱根比赛，你愿意多看一眼哪种经历？',
         '我从选发车位开始，把这一场怎样跑的记下来|我停下来回想箱根这一条线和当时的光线', 'simulation_process_recording style_director', MODES+' '+CUP)),
    slot(10, '什么让你愿意再开一圈', '回顾对设置、单项训练和收集成果的偏好。',
        ('已经跑过好几圈同一条赛道。你后来通常是为什么再开一圈？',
         '分段里还有一个想压下来的成绩|刚换了一项配置，要看看圈里的差别', 'practice_seeker try_available_setup', MODES+' '+BUILD),
        ('回想一次错过目标的 Rivals。哪种事会让你愿意重新打开它？',
         '我还想把榜上盯着的那个用时比过去|我想先看各段反馈，弄清错在哪里再跑', 'rank_worker puzzle_breaker', MODES),
        ('藤见街道玩过几次。下一次你主要想重看哪件事？',
         '整条路线一段段连起来的那种感觉|找自己老是没走顺的那一段，再练一次', 'cozy_resident practice_seeker', TRACK+' '+MODES)),
    slot(11, '赛后想保留哪块经历', '用只依赖游戏内部选择的比赛回顾识别持续兴趣。',
        ('想起一场很满意的自建比赛。你更愿意复用哪一项？',
         '车型和圈数，照这套设置再办一轮|天气和时段，换车也继续用这套画面', 'systems_builder style_director', MODES),
        ('想起一次自己在私人赛做房主。下次最想再试的是哪项设置？',
         '换发车顺序，看看同一批人从不同位置开始|换赛事长度和规则，试我们更喜欢哪一种', 'try_action_variant compare_available_setup', MODES+' '+CAREER),
        ('生涯赛跑完一组后，你后来最愿意回去做哪件事？',
         '重新排一个比原先更靠后的发车位，挑战自己|照原来的排位再跑一次，换一种车辆升级方案', 'score_goal_attempt build_alchemist', CUP+' '+BUILD)),
    slot(12, '下一次打开游戏先去哪', '以真的可选择模式结束于玩家的长期游玩取舍。',
        ('下次打开《极限竞速》，想接着用那辆常开的车。第一站你会点哪儿？',
         '先去车库，把剩下的车点用在一个想试的改件上|先去自由赛，把它带到喜欢的那条线路', 'build_alchemist cozy_resident', MODES+' '+BUILD),
        ('想重做一项。原先的涂装和那条计时纪录，你会先动哪边？',
         '回涂装编辑器，做一个同色不同摆法的新版本|回计时，看看能不能超过自己原来的成绩', 'style_director score_goal_attempt', BUILD+' '+MODES),
        ('离开几个月又回到生涯，两个杯赛都开着。你最想找的是哪一页？',
         '之前跑一半的那一组，从上次的位置接着跑|已经回归的巡回赛，看看有哪些以前错过的车', 'quest_progress_review collector', CAREER+' '+CUP)),
]

PACKS = [pack('forzamot255', 'Forza Motorsport 极限竞速', ['steam-2440510'],
              'PC 2023 版 · 生涯、自由赛与计时', QUESTIONS,
              ['车辆升级采用 Update 6 后规则，后续赛事以已解锁状态作答。',
               '私人房或公共大厅均有单人可回答的替代；题目只讨论软件内菜单和赛道玩法。'])]
