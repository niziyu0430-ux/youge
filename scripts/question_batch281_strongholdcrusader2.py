"""Stronghold Crusader 2 questionnaire for the Windows Steam base game."""

from question_authoring import SIGNALS, pack


PREFIX = 'SHC2232890'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', 'Firefly：Steam 本体与简体中文支持',
              'https://store.steampowered.com/app/232890/Stronghold_Crusader_2/?l=schinese', 'developer',
              ['App 232890、Windows 本体、简体中文界面、自由建造和地图编辑'],
              '商店页仍用英文标题。采用长期通用中文名《要塞：十字军东征2》。'),
    reference('BUILD', 'SteamDB：Windows 公开构建',
              'https://steamdb.info/app/232890/depots/', 'store_build_history',
              ['Windows 公开 build 23644653 于 2026-06-09 构建'],
              '只确认正式分支，未把分支时间当成游戏内新功能的发布时间。'),
    reference('FIRE', 'Firefly：本体内容和付费附加内容介绍',
              'https://fireflyworlds.com/games/crusader2/', 'developer',
              ['沙漠经济、自由建造、内部地图编辑、理查与萨拉丁'],
              '题目不需要另购 DLC。'),
    reference('MANUAL', 'Firefly：官方 PC 手册',
              'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/232890/manuals/Stronghold_Crusader_2_Manual_EN.pdf?t=1758108322',
              'developer', ['仓库和粮仓、苹果/奶酪/肉/面包、系牛桩、茅草屋和劳动力、市场、满意度、事件与原版模式'],
              '优先采用游戏参数和已开放的菜单，个别旧数据与中文实录不用于判断。'),
    reference('EDITOR', 'Firefly：Stronghold Crusader 2 官方地图编辑指南',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=353757026', 'developer',
              ['地图地形与资源、场景开局物资、建筑可用性、地图事件及马车站供货'],
              '用本体自带工具编辑虚构地图；不涉及真实攻防。'),
    reference('EDITHELP', 'Firefly：PC 地图编辑器帮助',
              'https://firefly-studios.helpshift.com/hc/en/6-stronghold-crusader-2/section/82-map-editor/', 'developer',
              ['Windows 版地图编辑器及设定'],
              '只用于核对本体可用性。'),
    reference('SANDBOX', 'Firefly：官方自由建造演示',
              'https://www.youtube.com/watch?v=IcOJIAT4ZR4', 'developer',
              ['已安装本体的自由建造城镇与布局界面'],
              '仅用开场建造和经营片段。'),
    reference('MAPS', 'SteamDB：本体游戏安装包的自由建造地图',
              'https://steamdb.info/depot/232891/', 'store_build_history',
              ['PC 本体地图资源带有 Freebuild Empty Desert 与 Freebuild The Beach'],
              '只用确认为本体自由建造的地图。'),
    reference('ZH', '中文版实录：茅草屋、酒馆、市场和镇内建筑',
              'https://www.gamersky.com/handbook/201409/469844_3.shtml?tag=wap', 'firsthand_gameplay',
              ['本体中文版房屋容量预览、食物生产、市场和民心相关建筑'],
              '精确容量和费用以当前可见面板为准，不沿用早期实录的不同数值。'),
    reference('ECO', '中文版实玩：木料、仓库、粮仓与收支',
              'https://www.gamersky.com/handbook/201410/472756.shtml', 'firsthand_gameplay',
              ['仓储、市场自动交易、民心、木料和城镇经济'],
              '只用可以交叉确认的机制，不采用攻略的固定阵容或配比。'),
    reference('POP', '中文版实玩：劳动力和人口界面',
              'https://wap.gamersky.com/gl/Content-471351_2.html', 'firsthand_gameplay',
              ['人口上限、民心和供给对营火处可用人手的影响'],
              '只用界面读数和对应的模拟调整。'),
    reference('SALADIN', 'PC 原版实录：萨拉丁战役的开局建设',
              'https://www.gamepressure.com/strongholdcrusader2/crusader-incursion/z36d72',
              'firsthand_gameplay', ['Crusader Incursion 可在城内建造食物、伐木与民用经济设施'],
              '仅引用开局的经营和任务画面。'),
    reference('CAMPAIGN', 'PC 原版实录：萨拉丁战役章节',
              'https://www.gamepressure.com/strongholdcrusader2/learning-campaign-saladin/z26d71',
              'firsthand_gameplay', ['原版 Saladin 学习战役的章节及理查战役入口'],
              '只采用本体任务背景和不同场景画面。'),
]


SLOTS = [
    ('两座仓先摆在哪里', '用一场沙盒的地块、仓储与可见通路比较布局优先级。', [
        ('自由建造开局只能落一个仓库。你把它放在林子边，还是放在几块空的工坊地中间？',
         'MANUAL SANDBOX ECO', [('放林边，先让伐木工回仓库少走一些路', 'c'),
                                ('放空地中间，想给后面的工坊留一圈位置', 'q')]),
        ('绿洲附近能放粮仓，城堡旁也留了一块地。你先把粮仓放在新农田边，还是跟城里的建筑摆在一起？',
         'MANUAL SANDBOX FIRE', [('放农田边，想早点看第一批果子入仓', 'g'),
                                 ('放城堡旁，想让粮仓和城里的布局排在一起', 'a')]),
        ('采石场和铁矿都能用，手头只够先建一处配套的系牛桩。你想先让哪种货进仓？',
         'MANUAL ECO ZH', [('先运石料，我想先备齐给下一批建筑用的料', 'g'),
                           ('先运铁料，我想让库存里先多一种能卖的货', 'c')]),
    ]),
    ('绿洲这块地给谁', '通过单一食物与多种配给，以及多段生产中的卡点做选择。', [
        ('粮仓只有苹果。绿洲还剩一块地，你再开一座果园，还是换一座奶牛场添奶酪？',
         'MANUAL ECO ZH', [('再开果园，想先把最熟的粮食产出做稳', 'c'),
                           ('开奶牛场，我想用两种食物把民心抬起来', 'g')]),
        ('有小麦和面包房，仓库却没有面粉。你先造磨坊补上这一步，还是拿木料开一个能直接出食物的果园？',
         'MANUAL ECO ZH', [('先造磨坊，想让这条已经开始的面包产线跑起来', 'p'),
                           ('先开果园，让粮仓早点多一项能吃的食物', 'c')]),
        ('沙盒的麦田和啤酒花田都能再放一块。面包房和酒馆都想多要一批货，你先种什么？',
         'MANUAL SANDBOX ECO', [('种小麦，想先把粮仓的面包补起来', 'g'),
                                ('种啤酒花，想让酒馆有多一点酒可分', 'o')]),
    ]),
    ('民心往下掉了一格', '用不同民心来源、库存和金币收支衡量当前优先级。', [
        ('民心页显示税收拖了后腿，粮仓食物还多。你先降一点税，还是多发一档食物？',
         'MANUAL ECO POP', [('先降税，想先把这项负面数值拉回来', 'k'),
                            ('多发食物，希望金币照收，也让库存派上用场', 'q')]),
        ('酒馆还有酒，仓库也留着给礼拜用的蜡烛。民心偏低时，这次你先调高啤酒配给，还是多安排礼拜？',
         'MANUAL ZH ECO', [('调酒馆，想把这批已经酿出来的酒用掉', 'c'),
                           ('调礼拜，想看看蜡烛这一路能撑多久', 't')]),
        ('民心还行，进城的人走得慢。你先降一档税，还是给城堡旁仍空着的位置盖一间大茅屋？',
         'MANUAL POP ZH', [('先降一档税，想让新村民早点来', 'o'),
                           ('先把茅屋盖好，让后来的人有空房住', 'g')]),
    ]),
    ('城里到底缺人还是缺房', '根据茅屋容量、营火劳动力与建筑开关为城镇调配人手。', [
        ('营火旁没闲人，粮仓存货还够，面包房在等人。这时你先停一个非急用的工坊，还是等新人进城？',
         'MANUAL POP ZH', [('先停一座，让现在的人去面包房干活', 'c'),
                           ('等新人进城，想让其他工坊继续生产', 'h')]),
        ('同一间茅屋，靠主堡能住更多人，外圈那间便宜些。木料紧时，你打算把这一间盖在哪？',
         'MANUAL ZH POP', [('盖在主堡旁，想一次多安排几个人', 'g'),
                           ('盖在外圈，把这点木料留给别的建筑', 'q')]),
        ('人口已经挤满了，下一座房子和新果园都还没建。你先把这批木料交给谁？',
         'MANUAL POP ZH', [('盖茅屋，想先把限制住的人口上限打开', 'c'),
                           ('盖果园，想先让粮仓撑得住更多住进来的人', 'p')]),
    ]),
    ('用市场把哪笔账周转开', '观察手动交易、自动阈值和有限库存处理的不同做法。', [
        ('仓库木料见底，市场还能买。你现在花金币补一批，还是先添伐木营地等木料回仓？',
         'MANUAL ECO ZH', [('现在买，想把刚排好的城镇建筑先盖起来', 'c'),
                           ('等伐木进账，想省下钱继续经营城镇', 'p')]),
        ('市场可以自动卖出超出的粮食，你今天又准备调高配给。你先开自动出售，还是先看粮仓一天剩多少？',
         'MANUAL ECO ZH', [('先开自动卖，想让多余的粮食早点换钱', 'c'),
                           ('先看库存变化，不想把新配给要用的粮也卖了', 'q')]),
        ('仓库的蜡烛快用完了。市场能买，也能造蜡烛工坊。你这笔金币先花在哪？',
         'MANUAL ZH ECO', [('先买一批，让礼拜还能照原来的档位开', 'h'),
                           ('先添工坊，想让这项配给以后能在镇里做出来', 'g')]),
    ]),
    ('自由建造的事件开关', '用实际灾害事件、民心窗口与沙盒设定动机比较下一步。', [
        ('自由建造能打开随机事件。你这局想开着，看镇子怎么应付变化，还是关掉专心做城镇布局？',
         'MANUAL STEAM SANDBOX', [('开着，想看看库存和民心会怎样被打乱', 't'),
                                  ('关掉，想慢慢把城镇按自己的想法摆好', 'a')]),
        ('蝗虫刚毁了一批作物，民心也掉了。你先从市场买点粮顶上，还是先把粮仓的配给降一档？',
         'MANUAL ECO FIRE', [('先买一批，想让配给暂时保持原样', 'o'),
                             ('先降配给，剩下的金币还要留给城里别的事', 'q')]),
        ('事件消息刚跳出来，仓库和营火都还在运转。你先打开民心详情看影响，还是点仓库看存货够不够？',
         'MANUAL ECO POP', [('先看民心，想弄懂刚才是哪一项变了', 'k'),
                            ('先看库存，想知道接下来有没有东西会用完', 'g')]),
    ]),
    ('地图编辑器先定一件事', '选择怎样搭建可玩的沙盒场景、起步资源与物资配送。', [
        ('自己做一张自由建造图，你先画绿洲和林地，还是先摆主堡与几块可用的资源？',
         'EDITOR STEAM SANDBOX', [('先画绿洲，想让开局看一眼就有想盖的地方', 'a'),
                                  ('先摆城和资源，想尽快试试它能不能开起来', 'q')]),
        ('自制地图要考验食物周转。你会先在场景里改起始粮食，还是设置一个定时发生的非战斗事件？',
         'EDITOR EDITHELP MANUAL', [('先改开局粮食，想测试两种库存各能撑多远', 'k'),
                                   ('先设置事件，想看看这个城最怕哪一次变化', 't')]),
        ('编辑器里要给一个村落领地设马车站。你让它给主城送粮，还是给主城送石料？',
         'EDITOR MANUAL', [('送粮，想把主城的食物主要交给这个村子', 'g'),
                           ('送石料，想让主城专心做它自己的配给', 'q')]),
    ]),
    ('换一张图或一条开局', '用本体模式选择与 3D 地图环境区分创作、开拓和验证。', [
        ('自由建造里有海滩和空旷沙漠两张图。下一次开局，你想在哪儿放仓库？',
         'MAPS FIRE SANDBOX', [('先开海滩，想让城镇顺着水边的地形长起来', 'a'),
                               ('先开空旷沙漠，想试试怎么用宽一些的地规划镇子', 'q')]),
        ('想练一遍萨拉丁学习战役的城镇开局。你先开那一关，还是先在自由建造拿同样的建筑练布局？',
         'CAMPAIGN SALADIN MANUAL', [('先进战役，想按任务界面里的进度走一遍', 'c'),
                                     ('先自由建造，想把几座建筑的摆法摸熟', 'k')]),
        ('同一张自定义地图的绿洲已经看熟了。开下一局时，你保持资源设置换一张图，还是在原地图上改开局物资？',
         'EDITOR MANUAL STEAM', [('换地图，想看看别处的绿洲和城镇怎么摆', 'w'),
                                 ('留在原图，想看物资一变，哪一项会先卡住', 'k')]),
    ]),
    ('城镇成形时最想看哪一幕', '回顾食物链、工人及绿洲布局中有区别的记忆。', [
        ('城里第一次从麦田做到粮仓有面包。你更想回看磨坊开始动起来，还是第一批面包送到粮仓？',
         'MANUAL ZH ECO', [('看磨坊，想记住这条线原来卡在中间哪一步', 'k'),
                           ('看面包进仓，想看到前面的活终于做成了', 'c')]),
        ('第一次把城建人口做起来后，你更记得主堡旁突然多出好几间茅屋，还是营火旁终于一直有人等活？',
         'MANUAL POP ZH', [('记得茅屋，想再看空地变成城镇的样子', 'a'),
                           ('记得营火，终于能随时找到人接下新工作', 'o')]),
        ('回想城里第一次持续供上啤酒，你更想看酒馆配给能调上去的时候，还是仓里酒桶慢慢堆起来的时候？',
         'MANUAL ECO ZH', [('看配给变化，想知道民心里那一项涨了多少', 'o'),
                           ('看成品进仓，想看看这一条线是怎么做顺的', 'g')]),
    ]),
    ('碰上事件最记得什么', '从自由建造的实际突发事件和反馈回顾改变开局的节点。', [
        ('沙盒第一次碰上蝗灾，你更记得作物消失时的地图，还是后来重新调整配给，把库存稳下来的时候？',
         'MANUAL ECO FIRE', [('记得地图，想再看那一下把原来的布局打乱了多少', 'a'),
                             ('记得配给，想看自己后来怎样把库存拉回来的', 'p')]),
        ('试过打开和关闭随机事件后，哪种存档你更想接着玩？',
         'MANUAL SANDBOX STEAM', [('开着事件的，想看下一次变化会不会改掉原计划', 't'),
                                  ('关着事件的，想把这座镇慢慢补成想要的样子', 'a')]),
        ('一场开着随机事件的自由建造结束后，你想再看民心里哪些项目波动最大，还是回到最早尝试的绿洲布局？',
         'MANUAL SANDBOX POP', [('看民心，想弄清当时是哪里让进城的人变少了', 'k'),
                                ('回到布局，想再决定哪些地方应该早点留出来', 'q')]),
    ]),
    ('从哪个开局再进沙漠', '用原版战役和编辑过的地图比较重玩兴趣。', [
        ('两个本体学习战役都玩过。重开时，你更想跟理查的开场走一遍，还是回萨拉丁的开局看看？',
         'MANUAL FIRE CAMPAIGN', [('回理查，想重看这个战役怎么把人带进地图', 's'),
                                  ('回萨拉丁，想看看换一方后第一座城怎么开始', 'w')]),
        ('在萨拉丁的 Crusader Incursion 里建过城镇后，你想重试当时的食物安排，还是回看同一战役的下一张地图？',
         'SALADIN CAMPAIGN MANUAL', [('重试原城，想看另一种粮食组合会怎么样', 'k'),
                                    ('看下一张图，想看看新的城镇起点是什么样', 'w')]),
        ('自制过一张村落领地给主城送货的图。你最想回看第一辆马车动起来，还是回编辑器把它的货种改掉？',
         'EDITOR MANUAL SANDBOX', [('回看马车，想记住村里终于把东西送出来的那次', 'o'),
                                  ('回去改货种，想试试换一条供给关系会怎样', 't')]),
    ]),
    ('市镇收支的哪一处最难忘', '回顾长期配给、贸易和资源设施怎样改变一局的经营感受。', [
        ('终于不用每次进仓库手动补木料时，你更想回看市场第一次自动买入，还是自己林地的第一批木料进仓？',
         'MANUAL ECO ZH', [('看自动买，想再确认那一档库存是怎么设的', 'q'),
                           ('看木料进仓，更记得这是镇里自己做出来的东西', 'g')]),
        ('粮仓从一两样菜变成种类齐全后，你最想回看城边多出的几栋生产建筑，还是民心面板上的食物变化？',
         'MANUAL POP ZH', [('看那些建筑，想看看绿洲是怎样一点点用起来的', 'a'),
                           ('看民心变化，想弄懂当时为什么更容易招到人', 'k')]),
        ('在自由建造中建过教堂或清真寺后，你还想重看正式启用礼拜的那刻，还是再安排那一段蜡烛从哪儿来？',
         'MANUAL FIRE ZH', [('回看第一次开礼拜，喜欢镇上多出这一项活动', 'a'),
                            ('再安排蜡烛，想试试这项供应还能怎么做得稳', 'g')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按照《要塞：十字军东征2》PC 本体的城镇经营、事件、沙盒和原版战役体验作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.stronghold-crusader-2-base-pc', '要塞：十字军东征2', ['steam-232890'],
    'Windows Steam 本体及已进入公开分支的免费更新',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 232890，Windows 公开 build 23644653（2026-06-09 构建）。Steam 商店使用英文标题，提供简体中文界面。',
        '主要使用仓库、粮仓、村民、市场、绿洲、自由建造和编辑器，原版理查与萨拉丁战役只用场景复盘与城镇菜单。',
        '开局需保有题中资源并打开对应菜单。新增图为原版免费更新，其他续作和付费战役未纳入。',
    ),
)]
