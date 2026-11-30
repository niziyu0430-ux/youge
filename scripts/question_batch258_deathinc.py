"""Have a Nice Death, native PC 1.0-era full release."""
from question_authoring import pack, question, source


BASE = 'DINC258_BASE'
FLOORS = 'DINC258_FLOORS'
DEPT = 'DINC258_DEPT'
ITEMS = 'DINC258_ITEMS'
OFFICE = 'DINC258_OFFICE'
CONTRACTS = 'DINC258_CONTRACTS'
SOURCES = [
    source(BASE, 'Magic Design Studios 与 Arc Games：祝你好死',
           'https://store.steampowered.com/app/1740720/Have_a_Nice_Death/?l=schinese',
           'official_store', 'PC 正式版和最终部门|公司电梯、不同部门及固定员工|诅咒取舍及重开流程'),
    source(FLOORS, 'Have a Nice Death 游戏资料站：各楼层',
           'https://have-a-nice-death.fandom.com/wiki/Floors', 'gameplay_documentation',
           '电梯按奖励类型选楼层|休息室无敌人、有员工、冰箱、补给机|商店有购买栏与旧道具回收|控制室改造和升级'),
    source(DEPT, 'Have a Nice Death 官方游戏资料站：部门',
           'https://haveanicedeath.wiki.gg/wiki/Departments', 'gameplay_documentation',
           '毒废部门、病患部门、自然灾害部门、休息室和员工设定|部门有不同员工与视觉主题'),
    source(ITEMS, 'Have a Nice Death 官方游戏资料站：资源与物品',
           'https://haveanicedeath.wiki.gg/wiki/Items', 'gameplay_documentation',
           '灵魂币用于本轮商店和升级|彩晶可用于商店与控制室|金锭是跨轮次解锁货币|补给与上限提升'),
    source(OFFICE, 'Have a Nice Death 官方游戏资料站：乔与办公室商店',
           'https://haveanicedeath.wiki.gg/wiki/Joe', 'gameplay_documentation',
           '乔用金锭解锁物品和食品|部分解锁目标可减价|办公室商店可提升合同容量'),
    source(CONTRACTS, 'Have a Nice Death 官方游戏资料站：乔瑟琳',
           'https://haveanicedeath.wiki.gg/wiki/Jocelyn', 'gameplay_documentation',
           '每轮在进电梯前选合同|用金锭换一批|有时可同时选择多份合同'),
]
for record in SOURCES:
    record['checked_at'] = '2026-12-01'


def slot(number, scene, purpose, first, second, third):
    text, labels, signals, sources = first
    alt_text, alt_labels, alt_signals, alt_sources = second
    last_text, last_labels, last_signals, last_sources = third
    alt = (alt_text, alt_labels, alt_signals)
    item = question(number, scene, text, labels, signals, purpose, sources, alt)
    item['variants'][1]['source_ids'] = alt_sources.split()
    last = question(number, scene, last_text, last_labels, last_signals, purpose,
                    last_sources, alt)['variants'][0]
    last.update(key='ALT2', scene=scene+'的第三个场景')
    item['variants'].append(last)
    return item


QUESTIONS = [
    slot(1, '电梯里先去哪层', '用显示在电梯内的实际奖励取舍开局。',
        ('电梯上显示装备储藏和生命／法力部门。手上的搭配能用，生命上限还没加。你选哪层？',
         '去生命／法力部门，给这轮多留一点余地|去装备储藏，找能改变当前搭配的东西', 'survival_status_review build_alchemist', BASE+' '+FLOORS),
        ('准备去下一层。电梯一边是金库，一边是以前没选过的高风险楼层。你怎么走？',
         '去金库，给后面的商店留预算|去以前没选过的楼层，看这一轮会遇上什么', 'mission_preparation_plan w', FLOORS+' '+ITEMS),
        ('电梯同时能去装备储藏和灵魂币／彩晶层。你手里的装备还不错。往哪儿走？',
         '走装备储藏，看看要不要改一套|去拿资源，考虑下次在控制室怎样升', 'try_action_variant work_task_preparation_plan', FLOORS+' '+ITEMS)),
    slot(2, '诅咒先看加成还是代价', '区别比较面板、扩展搭配和接受玩法代价。',
        ('一张诅咒正配现在的法术，但带着你不喜欢的代价。另一张没这个代价。你怎么选？',
         '接下代价，先让这套法术变完整|选代价更合适的那张，继续按现在的路线走', 'build_alchemist compare_available_setup', BASE),
        ('出现三张诅咒，其中两张都能用。一张加强已经顺手的这套，一张适合试另一个方向。挑哪张？',
         '给顺手的这套继续加一张|改选另一张，试试能不能凑出新组合', 'stated_objective_progress build_alchemist', BASE),
        ('选诅咒的界面刚出来。两张看着都合用，其中一张会把你带到另一条分支。先做什么？',
         '看当前诅咒树，顺着已经点的分支补|选没走过的分支，让后面遇到的牌变一变', 'puzzle_action_plan w', BASE)),
    slot(3, '商店一笔钱怎么买', '用物品栏和本轮零钱呈现立刻用与留预算。',
        ('到了当轮商店。灵魂币只够拿一份补给，也可以买一张诅咒。你选哪个？',
         '先补给，解决眼前状态|买诅咒，把这轮的搭配接下去', 'survival_status_review build_alchemist', FLOORS+' '+ITEMS),
        ('商店有件装备你想换着试，两件旧装备也都能继续用。你会怎么做？',
         '拿一件旧装备去处理掉，换个新组合|照原搭配离开，把钱留给控制室', 'build_alchemist work_task_preparation_plan', FLOORS+' '+ITEMS),
        ('已经到了当轮商店，喜欢的东西可以现在买，还有没去的控制室。你要先怎么花？',
         '买眼前这件，拿出去先用几层|留灵魂币，等能升级手上熟悉的东西', 'try_available_setup stated_objective_progress', FLOORS+' '+ITEMS)),
    slot(4, '控制室先动哪一块', '引用游戏内升级界面上的实际按钮，不问真实攻击操作。',
        ('进了控制室，只够先升一项。手上最常用的装备和刚换的法术都能升。给谁？',
         '给这一轮已经用顺手的装备|给新法术，想让接下来的搭配成型', 'stated_objective_progress build_alchemist', FLOORS+' '+ITEMS),
        ('你手里只有一颗彩晶。控制室能用它，之后商店也可能用得上。现在怎么定？',
         '先在控制室用，当前配置刚好缺这一项|把彩晶留着，下一次到店多看一栏', 'purchase_available_upgrade work_task_preparation_plan', ITEMS+' '+FLOORS),
        ('控制室显示普通升级和镰刀改造。两项你都带了合用的东西。先看哪一栏？',
         '先看这把镰刀可以改成什么形态|先看普通升级，找我现在最常用的那件', 'build_alchemist objective_requirement_review', FLOORS+' '+ITEMS)),
    slot(5, '休息室要留给什么', '用休息室补给、闲聊和带往下一层产生实际停留差异。',
        ('在休息室，员工还在聊天，冰箱也还没看。你先进哪边？',
         '走过去听完他们说的那段事|先看冰箱里有什么能补给', 'story_keeper survival_status_review', FLOORS+' '+DEPT),
        ('休息室的冰箱你已经拿过，手上还有可用的资源。你这段空闲怎么过？',
         '看看别的补给装置还有没有我用得上的|把资源留着，去听员工聊今天的事', 'objective_requirement_review story_keeper', FLOORS+' '+ITEMS),
        ('刚过一个部门，你在休息室停下。补给找到了，出口也在眼前。还会留多久？',
         '看一看房间和员工，今天第一次走到这|把补给带上，继续走剩下的部门', 'w stated_objective_progress', FLOORS+' '+DEPT)),
    slot(6, '合同带着哪个进门', '把新一轮的合同目标和套组目标放在真实选项上。',
        ('乔瑟琳的合同里，一张符合你平时做的事，一张会逼你试个新玩法。你签哪张？',
         '选顺手的，先按自己熟悉的方式玩|选要换个玩法的，给这轮一个新目标', 'compare_available_setup self_selected_goal_progress', CONTRACTS),
        ('眼前几张合同都差一点意思。可以直接挑一张，也能用金锭换一组。你选哪个？',
         '最合适的那张签了，留着金锭|用金锭换一组，想找个能配这轮计划的', 'management_status_review purchase_available_upgrade', CONTRACTS+' '+OFFICE),
        ('办公室里有商店和合同区。你今天先想给下一轮加一个条件，还是加一份以后能刷到的物品？',
         '去看合同，先给这轮定件想完成的事|去乔那里，选想在以后轮次遇到的物品', 'self_selected_goal_progress collector', CONTRACTS+' '+OFFICE)),
    slot(7, '办公室金锭付给什么', '分清永久解锁与本轮花费，用玩家看见的进度作答。',
        ('回办公室了，乔那里有一份食物能解锁，也有喜欢的新东西可以往道具池里加。你先选什么？',
         '解锁食物，想让休息室多一种补给|解锁新东西，想在下一轮试试它', 'survival_status_review build_alchemist', OFFICE+' '+ITEMS),
        ('乔的商店里，想要的物品现在买得起，继续完成条件还能看到折扣。你怎么安排？',
         '现在先解锁，早点把它加进轮次里|先做折扣条件，把金锭留给别的项目', 'purchase_available_upgrade quest_progress_review', OFFICE),
        ('金锭够先买一项。合同容量和一个想收进池子的道具都可选。你会买什么？',
         '先加合同容量，以后能带更多目标|先解锁那个道具，给之后的搭配多一项', 'systems_builder collector', OFFICE+' '+CONTRACTS)),
    slot(8, '这个楼层要不要多转一圈', '把探索、对话和下一楼资源写成实际选择。',
        ('毒废部门这层的出口已经到了，你看到沿路还有个没走到的开口。现在怎么走？',
         '回头看看那边，想知道这一层生成了什么|就坐电梯，先去计划里要拿奖励的一层', 'w stated_objective_progress', DEPT+' '+FLOORS),
        ('部门入口有人在说话，去电梯的路也通了。你先做什么？',
         '停下听这次员工在说什么|去电梯看下一层能选哪些奖励', 'story_keeper objective_requirement_review', BASE+' '+FLOORS),
        ('这层已经走过最熟悉的那条路，刚发现另一处能落脚的平台。你还会做什么？',
         '过去看一眼，补自己没见过的角落|先走电梯，保持这一轮目前的节奏', 'w pace_flexible', BASE+' '+FLOORS)),
    slot(9, '回想最舒展的一次重开', '具体到合同、部门分支或诅咒，回顾复玩动力。',
        ('想起一次很想重开。你最期待下一轮先发生什么？',
         '看到乔瑟琳给了什么新合同|重新在诅咒树上搭一套不同的配置', 'self_selected_goal_progress build_alchemist', CONTRACTS+' '+BASE),
        ('回想有一轮折返好几次，才找到想试的搭配。什么让你愿意再来？',
         '新拿的法术和已经选的诅咒接上了|把同一套配置越用越熟，后面走得更顺', 'build_alchemist practice_seeker', BASE+' '+ITEMS),
        ('第一次进一个新部门时，最让你想再找机会去的是哪点？',
         '想看这个部门下一次会生成怎样的楼层|想把刚看到的员工对话和前面的事接起来', 'w story_keeper', BASE+' '+DEPT)),
    slot(10, '最记得的是哪一层的样子', '评价美术、职场叙事和使用楼层工具的感受。',
        ('想起毒废部门，哪种细节最先回来？',
         '和其他楼层不一样的颜色和背景|我那轮在电梯里特地选了哪类补给', 'style_director mission_preparation_plan', BASE+' '+DEPT+' '+FLOORS),
        ('回想疾病部门，那一轮你最愿意再看看什么？',
         '部门里这次遇到的员工和工作的样子|当时我用什么配置继续到了下一层', 'story_keeper try_available_setup', BASE+' '+DEPT),
        ('想到休息室的时候，你印象更深的是哪件？',
         '结束一层后，停下来听见办公室的闲聊|看一眼补给就知道下一段想走哪里', 'cozy_resident mission_preparation_plan', DEPT+' '+FLOORS)),
    slot(11, '一次好搭配怎么记住', '回顾确实可见的升级、新路线和获得物品。',
        ('回想你升级过的一次老装备。什么最值得再试？',
         '换另一个升级，比较下一层的感觉|维持原升级，试试能多走到哪个部门', 'try_action_variant score_goal_attempt', FLOORS+' '+ITEMS),
        ('你有一次选诅咒选到了平时不碰的一支。最想保留哪段？',
         '看它和我原来拿的法术什么时候接上|看接受了那条代价，后面怎么换了走法', 'build_alchemist accept_story_outcome', BASE),
        ('你曾为一轮特地攒资源到控制室。想起那次，先记得什么？',
         '我从电梯开始就想好资源留给哪一件|到了控制室，看到它真的换了一个样子', 'puzzle_action_plan feedback_engine', FLOORS+' '+ITEMS)),
    slot(12, '下一轮想从哪里开始', '回顾合同、员工故事和解锁名单中的长期取舍。',
        ('下次回办公室，要重新开始一轮，你最想先看什么？',
         '先看乔那里还有哪件可以解锁|先找乔瑟琳，看看今天能带什么合同', 'collector self_selected_goal_progress', OFFICE+' '+CONTRACTS),
        ('想起有一轮没走到你原来想去的部门。下一轮你会把注意力放哪儿？',
         '准备一套路上能维持下去的配置|沿途停下来看看那个部门前面漏掉的故事', 'build_alchemist story_keeper', BASE+' '+DEPT),
        ('有个员工只见过一回，还有一套诅咒只配了一半。真要再开一轮，你更想等哪次重遇？',
         '再听那个员工，看看还会说什么|再遇到另一张能跟诅咒配成一套的牌', 'story_keeper build_alchemist', BASE+' '+DEPT)),
]

PACKS = [pack('deathinc258', '祝你好死', ['steam-1740720'],
              'PC 正式版 · 死亡公司常规轮次', QUESTIONS,
              ['本轮灵魂币与彩晶、办公室金锭、诅咒及楼层选项分别核对。',
               '条件只依赖玩家确实看到或经历过的原版机制，未知路线可换题。'])]
