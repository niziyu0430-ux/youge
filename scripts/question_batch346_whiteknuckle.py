"""White Knuckle (Steam Windows Early Access, 3195790)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, support, scope):
    return {**source('WK346_' + key, title, url, kind, support, scope), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 简中：White Knuckle', 'https://store.steampowered.com/app/3195790/White_Knuckle/?l=schinese',
            'official_product', '2025 年 4 月 17 日原生 Windows 公开抢先、单人、第一人称快速攀升和道具管理', '正式商品名是英文，游戏暂未列简中。'),
    _source('CORE', 'Dark Machine Games：11 月 23 日 The Core 更新', 'https://store.steampowered.com/news/app/3195790/view/685271070563893965',
            'official_product', '第六区已开放、SAPS、三个子区、核心无尽、巢穴和核心循环、手套、陀螺仪和实验终端更新', '不虚构终章内容。'),
    _source('OPT', 'Dark Machine Games：捷径与辅助功能开发公告', 'https://steamcommunity.com/app/3195790/allnews/?l=swedish',
            'official_product', '9 月公开版本的抓点颜色和闪烁、声音提示字幕、镜头摇晃、抓握开关、两条捷径与计分规则', '后续可玩内容用 11 月更新核对。'),
    _source('OPTV', 'DreadXP：捷径与辅助功能已推出', 'https://www.youtube.com/watch?v=fercmNRq4u4',
            'official_product', 'Rotten Duct 与 Hadal Diver 路线和设置实机', '本体更新，1.0 仍待推出。'),
    _source('ANN', 'Dark Machine Games：周年更新公告', 'https://store.steampowered.com/news/posts/?enddate=1776445251&feed=steam_community_announcements',
            'official_product', '独立挑战、饰品和限制条件、无尽模式计分以及长期设施额度', '参数以当下公开分支为准。'),
    _source('NEST', 'DreadXP 与 Dark Machine Games：巢穴更新公告', 'https://www.gamespress.com/en-US/Smash-Hit-Speed-Climbing-Entity-Evading-Roguelite-White-Knuckle-Gets-B',
            'official_product', '巢穴出场、Symbiosis 过场、研究所与喂食区、Roach 商人、无尽模式', '只讨论虚构角色和玩法。'),
    _source('ACH', 'Steam 官方成就：White Knuckle', 'https://steamcommunity.com/achievements/3195790',
            'official_product', '教程、各区抵达、距离、挑战奖牌、壁画、设施额度和与 Strider 互动', '只采用游戏成就和可玩反馈。'),
    _source('COURSE', 'Steam PC 实玩：训练课程和本体成绩', 'https://steamcommunity.com/sharedfiles/filedetails/?id=3468367465',
            'firsthand_gameplay_reference', 'Advanced、Boost、Comms 等课程和奖牌门槛，正式游戏中的区域捷径', '不引用任何现实攀爬步骤或可迁移到现实的开锁行为。'),
    _source('RUN', 'Windows 逐区实玩：从筒仓到深渊', 'https://www.youtube.com/watch?v=wjk97ftJ9zo',
            'firsthand_gameplay_reference', 'Deep Storage、休息室、Air Exchange、Pipe Organ、Haunted Pier、Delta Labs 与锁闭过场', '只取当前仍在的地标、游戏反馈和路线选择。'),
    _source('BAR', 'Destructoid Windows 实玩：集市、设施和交易', 'https://www.destructoid.com/how-to-get-to-the-bazaar-in-white-knuckle/',
            'firsthand_gameplay_reference', '设施终端与选单、集市物品随机、头灯与背包、交易计数和软盘可选', '只比较已打开的游戏集市内行动。'),
    _source('REST', 'Steam PC 实玩：休息区的复活软盘', 'https://steamcommunity.com/app/3195790/discussions/0/570417860284875405/?ctp=1&l=bulgarian',
            'firsthand_gameplay_reference', '在部分休息区能看到休息终端、售货机与软盘复活次数', '不采用某个物品刷新率。'),
    _source('ART', 'Steam 实玩记录：壁画与不同种子', 'https://steamcommunity.com/sharedfiles/filedetails/?id=3563420338',
            'firsthand_gameplay_reference', '筒仓与后续环境里会出现壁画和手写记录，部分只出现在某些生成结果', '不复刻墙上的图文，不引用调试指令。'),
]


def _slot(number, scene, purpose, cases):
    variants = []
    for index, (title, prompt, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': title, 'text': prompt,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['WK346_' + key for key in references.split()], 'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '只按 Steam Windows《White Knuckle》已经接触过的虚构操作和体验作答，没玩过可换题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'whiteknucklepc346', 'White Knuckle', ['steam-3195790'],
    'Dark Machine Games 的 Steam Windows 本体抢先体验，核到 2026 年 11 月已开放的 The Core，涵盖单人战役与可选模式。',
    [
        _slot(1, '手感想先调成什么样', '比较抓握反馈、视效选择和操作习惯。', [
            ('Deep Storage 游戏中可设置抓点闪烁的颜色和提示动画', '在 Deep Storage 老看漏能抓的地方。你会给抓点提示换个颜色，还是保留默认颜色，再玩一轮试试？', 'OPT OPTV RUN',
             [('换成好认的颜色，想把注意力留给路线', 'y'), ('保留原样，先练到能一眼认出来', 't')]),
            ('走过通风段后可单独调镜头摇晃，保持其他操作', '过了筒仓的通风区，觉得画面抖得有点厉害。你会把摇晃调低，还是留着原来的晃动？', 'OPT RUN',
             [('调低，过通风区时想看得更清楚', 'y'), ('留着，那个摇晃让我更记得当时的气氛', 'a')]),
            ('设置中抓握用按住或切换两种玩家输入', '教程里试抓过几次后，你会用一直按住的抓握，还是打开按一下就能保持抓握？', 'OPT ACH PC',
             [('继续按住，松开的时机想自己掌握', 't'), ('打开切换，让手指有空注意别的操作', 'i')]),
        ]),
        _slot(2, '今天怎么练这一段', '比较教程、计时课和独立挑战。', [
            ('初学刚过教学，在战役和已经出现的第一条挑战间选择', '刚做完双手抓握的教程，你会马上进筒仓跑战役，还是先选一条已经开放的挑战课熟悉操作？', 'PC RUN ACH COURSE',
             [('进筒仓，想看后面的房间变成了什么样', 'w'), ('先用一条挑战课练习，觉得手熟了再开战役', 't')]),
            ('高级训练已拿奖牌但更高奖牌未拿可重试或切换另一道', 'Advanced Course 已经拿到银牌。你会重跑同一段把时间压下去，还是换到 Comms Array？', 'COURSE',
             [('再跑一遍高级课，想把刚才慢的地方练掉', 't'), ('换到通信阵列，留点时间看新路线', 'w')]),
            ('Boost Course 已开放，可从菜单与战役二选一', '今天就想短玩一会儿。你会打开 Boost Course 跑个计时，还是从筒仓开一趟战役？', 'ANN COURSE PC',
             [('跑一条短课，结束时能看到自己做了多快', 'k'), ('从筒仓开，新房间刷到什么就玩什么', 'w')]),
        ]),
        _slot(3, '已经见过的路还会再走吗', '比较已解锁的游戏捷径和常规关卡。', [
            ('居住区前已解锁 Rotten Duct 或走常规起始路线', 'Habitation 的休息区里，Rotten Duct 已经开了。你会这次走腐烂管道，还是按原路去居住区？', 'OPT OPTV',
             [('去管道，想看看少走几个区会换来什么', 'w'), ('走原路，还有居住区的房间想再认一下', 't')]),
            ('深渊衔接点已解锁 Hadal Diver 时有两条游戏路线', '到了深渊前，Hadal Diver 已经能走。你会去看那只跨空间的巨兽，还是再跑一次原来的深渊路线？', 'OPT OPTV',
             [('去看巨兽，想亲眼见一下那条不一样的路', 'w'), ('照旧跑深渊，想把上回不熟的那段过顺', 't')]),
            ('筒仓第一次开局之后可找到 Tangled Sink 已解锁分线', '回到筒仓开头，Tangled Sink 已经解锁。你会试这条岔路，还是沿 Deep Storage 进原来的战役？', 'RUN COURSE CORE',
             [('去岔路，开头能换个样就想看看', 'w'), ('照原路继续，熟悉的开场可以顺着走', 'y')]),
        ]),
        _slot(4, '休息室里还能做一件事', '比较可用设施、存钱和复活。', [
            ('休息区售货机有软盘和其他补给', '筒仓休息室的售货机里还有软盘，手上的钱只够先买一样。你会留次复活机会，还是拿补给继续走？', 'REST RUN',
             [('买软盘，下一段没摸熟也有机会从这儿试', 'y'), ('拿补给，更想把手头这一趟尽量走好', 'b')]),
            ('休息室可把手中资源换成下轮长期用的设施额度或留在当前', '这一趟已经攒了不少点数。你会现在存进设施账户，还是先看看这局的售货机有没有想用的东西？', 'ANN BAR ACH',
             [('先存起来，想给以后开的每一局多留些东西', 'g'), ('先看看货，眼下这趟还有好长一段', 'b')]),
            ('实验强化机有物品类、限时类和混合类三项可在当前选择', '实验强化机摆出物品、限时和混合三个选项。刚到休息室的你会拿哪种？', 'CORE ANN',
             [('物品，想拿个现在就能用的', 'b'), ('限时，想看看下一小段能提快多少', 'f'), ('混合，想试试没在一起用过的效果', 'i')]),
        ]),
        _slot(5, '集市里想把资源换成什么', '比较使用长期花费、购物或离开。', [
            ('能购买永久集市入口或继续积攒设施额度', '设施菜单里能买通往集市的权限了。你会先开这道入口，还是把额度留着再看别的升级？', 'BAR NEST ANN',
             [('先开集市，想亲眼看里面可以换什么', 'w'), ('留着额度，先对比几样升级再决定', 'y')]),
            ('集市随机货架同时出现头灯与容量饰物，额度只够一个', '集市这次既有头灯，也有加容量的包。你带来的东西只够换一个，想把哪个带走？', 'BAR NEST',
             [('头灯，后面的房间想看清些再走', 'w'), ('包，一趟多留一点物品会比较好安排', 'y')]),
            ('集市中罗奇的交互只有在已启用 Roach Mode 时可听或先交易', '开着 Roach Mode 见到罗奇，桌上的东西也能交易。你会先听他说话，还是先看桌上能换什么？', 'BAR NEST',
             [('听他说话，难得有个人在这地方跟我聊', 's'), ('先看货，刚好缺件能用在路上的东西', 'b')]),
        ]),
        _slot(6, '这一档要以什么方式开始', '比较已开放的模式、自订与外观。', [
            ('主菜单已解锁核心无尽和巢穴核心双区模式', '核心无尽和「巢穴＋核心」循环都解锁了，你会专练核心，还是让两区轮着来？', 'CORE',
             [('专跑核心，把新房间和提示认熟', 't'), ('让两个区轮着来，想看同一套装备怎么用', 'b')]),
            ('新开前可从默认另加已开放饰品或限制条件', '这趟从筒仓重新开。你会沿用默认规则练熟新房间，还是带上一项已经解锁的限制来试？', 'ANN CORE RUN',
             [('用默认，先把房间认清楚再加难度', 't'), ('加一条限制，看看规则变了这趟怎么走', 'i')]),
            ('新外观菜单在有安卓或辐射服手套后可选原样或换', '核心区解锁的新手套已经在外观栏里了。你会换上试试，还是留着原来的那双手？', 'CORE PC',
             [('换上，想以后每次抬手都能看见今天解锁的东西', 'c'), ('留着，已经习惯看旧手套在那些房间里的样子', 'a')]),
        ]),
        _slot(7, '结算出来之后做哪件事', '比较复活、分数反馈和新一轮。', [
            ('本轮失败时已存有效软盘可以续或开新局', '这趟停在管道区，休息室还存着一次软盘机会。你会从那里接着玩，还是从筒仓开一趟新的？', 'OPT REST RUN',
             [('接着玩，想把刚才栽跟头的那段再试一次', 't'), ('开新局，想看看开场刷一套新房间是什么样', 'w')]),
            ('结算分数基于速度与距离，下一轮可按自己记录设目标', '结算里有速度也有距离。下一局你会先争取比这趟走得更远，还是把已经会走的那段压快？', 'OPT ANN ACH',
             [('先走得更远，想看看没到过的房间', 'g'), ('先把熟路提速，想靠练习改掉几次停顿', 't')]),
            ('有多项无尽排行榜分组时可点开结果或直接重开', '玩完无尽，结算能看自己的分数位置。你会先去看榜上还有多少差距，还是直接开下一轮？', 'ANN OPT',
             [('先看榜，想知道这个分数和别人差多少', 'k'), ('开下一轮，刚才的手感还在，想趁热再试', 't')]),
        ]),
        _slot(8, '一路上碰到一点计划外的事', '比较停看、字幕选择和虚构生物。', [
            ('筒仓随机遇见墙上绘画时可观察也可照常出房间', '筒仓这次刷出一面以前没见过的壁画。你会停几秒把它看完，还是赶着去下一间？', 'ART RUN ACH',
             [('停一会儿，这一轮可能就这一面画', 'c'), ('先往前，今天更想看看自己能走到哪里', 'q')]),
            ('字幕方向性可以在无障碍配置开启或保持声音', '进 Pipeworks 后想知道声音从哪边来。你会打开带方向提示的声音字幕，还是继续靠耳机听？', 'OPT OPTV RUN',
             [('开字幕，有方向提示就更容易认出来', 'y'), ('留着耳机，想边走边辨声音', 't')]),
            ('遇到可互动的 Strider 时可以停下来摸它或继续', '碰到能互动的 Strider 时，你会多停一下摸摸它，还是抓紧时间去找下一间休息室？', 'ACH NEST PC',
             [('停一下，意外能摸到它这件事值得看看', 'o'), ('接着找休息室，先把这段进度留住', 'q')]),
        ]),
        _slot(9, '第一次玩觉得哪儿最好认', '回顾起步区域的画面和操作。', [
            ('第一回教程拥有分左右手各自独立的游戏动作', '刚分清哪一边管哪只手时，你更记得两只手终于配合上的瞬间，还是抬眼就看见筒仓还有好高？', 'ACH RUN PC',
             [('是两只手终于配合上，那一下算是找到手感了', 't'), ('抬头那一下，才知道这个地方有多夸张', 'a')]),
            ('Shattered Chambers 的楼层断裂和第一次开始产生自己的路线', '筒仓的 Shattered Chambers 里，你更记得破开的大片空间，还是后来在同一间终于认出了自己的路？', 'RUN PC',
             [('那个破开的空间，像突然看见这栋设施的另一面', 'a'), ('后来能认路，才觉得自己开始熟悉这一段', 'g')]),
            ('休息室与筒仓段落有明显节奏对比并能停给自己时间', '筒仓第一处休息室最让你记住的，是终于能停下来，还是桌边第一次能看到这趟有哪些东西可买？', 'RUN REST',
             [('是能停一下，前面几间房紧得都忘了歇', 'h'), ('是售货机，原来一趟里还能这样改自己的配置', 'b')]),
        ]),
        _slot(10, '哪一段像进了新地方', '回顾有明确地标的关卡印象。', [
            ('从 Pipeworks 中来到 Pipe Organ 的声音与管网', '进 Pipe Organ 后，你先想起的是密密麻麻的管线，还是那段一直能听见的机器声？', 'RUN ACH',
             [('管线，抬头都是另一层', 'a'), ('机器声，闭眼都能想起是走到了这里', 'f')]),
            ('居住区 Haunted Pier 和探索到不同布局', '走过 Haunted Pier 后，你更记得栈桥和远处的空间，还是转了一道弯终于看清下一间的那下？', 'RUN PC',
             [('栈桥和远处的空间，跟前面那些厂房很不一样', 'a'), ('拐过去看到新路，玩到这里还总有东西能发现', 'w')]),
            ('核心区场景由冷却管线、办公室和可见 SAPS 引导组成', '第一次到核心区，你更记得像无菌机房一样的冷却管线，还是 SAPS 再次出现后带来的变化？', 'CORE',
             [('冷却管线，看上去跟地下旧筒仓完全两样', 'a'), ('SAPS，从那时开始更想知道设施原来在做什么', 's')]),
        ]),
        _slot(11, '会记住这一轮里哪些小事', '回顾商人、阶段距离和巢穴故事。', [
            ('集市观察计价灯与由罗奇站在桌边完成交易', '换完第一笔集市交易，你更记得桌上计价灯终于亮了，还是罗奇居然能在设施里支一张桌子做生意？', 'BAR NEST',
             [('是灯亮的那下，刚才挑的东西终于值够了', 'f'), ('是罗奇，这种人居然会在这里等玩家上门', 's')]),
            ('看见自己已达到最初的高度成就', '第一次在结算看见自己上了五百米，你更记得这个数字，还是当时还说不好下一间长什么样？', 'ACH OPT',
             [('记得这个数字，之前还到不了那么高', 'g'), ('说不准下一间，这一下还想再接着玩', 'w')]),
            ('巢穴前 Symbiosis 过场里的虚构 Grub Mother 线', '走过巢穴前的 Symbiosis，你更想了解那只母虫怎么会在那里，还是好奇从这里往上会遇见什么？', 'NEST CORE',
             [('更好奇母虫，想知道设施里之前发生过什么', 's'), ('更想继续上去，从那一段才觉得路刚展开', 'w')]),
        ]),
        _slot(12, '为什么还想打开一次', '回顾奖牌、无尽周回和新图带来的动力。', [
            ('挑战取得第一个金牌可回忆成绩或细节熟悉度', '挑战课第一次跳出金牌时，你记得更清楚的是换了一枚奖牌，还是自己终于没在同一处慢下来？', 'COURSE ACH',
             [('记得牌子，金牌出来才看见这几次确实有用', 'k'), ('记得那一处，不用再停下来想下一步了', 't')]),
            ('完整无尽走过核心后实际可再回筒仓开始循环', '如果你在无尽里从核心循环回筒仓，更想起的是旧房间又认出来的感觉，还是同一趟能继续走的余劲？', 'CORE ACH',
             [('认出旧房间，开场像拿着后来的经历重看一遍', 'a'), ('想再走一圈，知道这趟还可以把距离拉长', 'g')]),
            ('核心更新给早期区域加入新房型，达到进度后进入池', '更新后又遇到筒仓新房间时，你更喜欢认出哪儿跟旧图不同，还是想把新房间练到跟旧图一样熟？', 'CORE RUN',
             [('想知道哪儿改了，这地方走过好多次还有新东西', 'w'), ('想熟悉路线，新房间也有能越跑越顺的时候', 't')]),
        ]),
    ],
    SOURCES,
)]
