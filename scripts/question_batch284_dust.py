"""Dust: An Elysian Tail, original Windows release on Steam."""

from question_authoring import pack, source, three_situations


SOURCES = [
    source('DUST_PC', 'Humble Hearts 的 Steam PC 产品页',
           'https://store.steampowered.com/app/236090/?l=schinese', 'official_product',
           'Windows 原作，Fidget 和 Ahrah、箱子、装备制作、支线和难度'),
    source('DUST_ACH', 'Humble Hearts Steam 成就',
           'https://steamcommunity.com/stats/DustAnElysianTail/achievements/', 'official_achievement_list',
           '技能宝石、Haley、蓝图制作、宝箱、挑战场、朋友笼、Fale 和 Bopo 支线'),
    source('DUST_PCPLAY', 'Steam PC 实玩成就记录',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=802133668', 'firsthand_gameplay',
           '起初的钥匙和 Aurora 村宝箱|朋友和避风港|滑行、藤蔓、二段跳|Haley、Matti 和挑战场'),
    source('DUST_ROUTE', '原作剧情实玩路线',
           'https://elysiantail.fandom.com/wiki/Dust_to_Dust', 'community_gameplay',
           'Glade 的开场、Aurora 村和 Archers’ Pass|Haley 的接收器|Abadis 森林、Mudpot、Sorrowing Meadows'),
    source('DUST_SIDE', '原作支线实玩记录',
           'https://elysiantail.fandom.com/wiki/Quests', 'community_gameplay',
           'Moska 与 Sarahi 的便条|Fale 的材料委托|FloHop 和 Mudpot|Bopo 想看雪'),
    source('DUST_WALK', '原作各章及支线的实玩记录',
           'https://www.trueachievements.com/game/dust-an-elysian-tail/walkthrough/3', 'firsthand_gameplay',
           'Aurora 村委托、铁匠蓝图、Moska 的森林便条、Fale 委托与送雪'),
    source('DUST_CN', '正体中文模组译者发布页',
           'https://www.codebay.in/2016/06/dustaet-cht-mod.html', 'community_translation',
           '《塵埃：幸福的尾巴》民间译名。题面保留人物英文原名便于对应 Steam 原作。'),
]
for reference in SOURCES:
    reference['checked_at'] = '2026-12-01'


SCENES = [
    ('从林间空地到村子', '观察初次进地图时偏好的注意点。', (
        ('从林间空地醒来，Ahrah 和 Fidget 已经跟上了。你想先赶去村子，还是慢慢看路？',
         '接着走，想知道这两位会带我去见谁|在林间多看两眼，想找还没看到的岔路', 's w', 'DUST_PC DUST_ROUTE'),
        ('刚到 Aurora 村，路上碰到可以搭话的村民。你先问候他们，还是先把村子转一遍？',
         '先聊天，想知道他们过得怎么样|先认认路，下次回村好找人', 'r p', 'DUST_ROUTE DUST_SIDE'),
        ('离开 Aurora 村前，手头已经有一项委托。你先帮村民做事，还是先去认 Archers’ Pass 的路？',
         '先做刚接的事，想给村民一个答复|先往新地图看看，回来再交委托', 'r w', 'DUST_ROUTE DUST_SIDE'),
    )),
    ('箱子和岔路', '区分收藏目标、推进和探索。', (
        ('在初期拿到一把钥匙，眼前正好有个宝箱。你现在就开吗？',
         '开，想知道第一把钥匙能开出什么|先留着，遇到更想开的箱子再用', 'c g', 'DUST_ACH DUST_PCPLAY'),
        ('回 Aurora 村时想起之前没开的宝箱。你会专门过去一趟，还是先把村里委托交了？',
         '走过去，把早先看到的箱子开了|先找等着回话的人，把那件事交代完', 'c r', 'DUST_PCPLAY DUST_SIDE'),
        ('在旧地图看到一个可以开的箱子，前面另一段路也从没走过。你先去哪个？',
         '先开箱子，别再漏过这个已知收获|走那段路，想知道会通到哪儿', 'c w', 'DUST_PC DUST_PCPLAY'),
    )),
    ('用新动作重走旧路', '区分熟悉操作、验证旧疑问和发现新地图。', (
        ('拿到滑行动作后，你想到以前没钻过去的低通道。你现在回去，还是接着往前？',
         '现在回去，那个通道早就想试|先走新路线，等碰到通道再用', 'i w', 'DUST_PCPLAY DUST_ROUTE'),
        ('藤蔓能爬了。你会先查这一片还有哪里能上，还是返回曾经够不到的地方？',
         '留在这片，想看看能连到什么新地方|回原来的断路，验证它是不是能通', 'w p', 'DUST_PCPLAY DUST_ROUTE'),
        ('二段跳到手，前面是新路，也有旧落脚点值得重试。你先去哪边？',
         '回旧落脚点，先把新动作练顺|沿新路走，想看看这次能到哪', 't w', 'DUST_PCPLAY DUST_ROUTE'),
    )),
    ('铁匠的蓝图', '区分投入时机、材料收集和与人交谈。', (
        ('在村里拿到铁匠委托后，你会马上去 Archers’ Pass 找 Haley，还是先把村里另一件事办完？',
         '现在去找她，想看看蓝图能做什么|先做完手头委托，不想来回挂着几件事', 'b q', 'DUST_SIDE DUST_WALK'),
        ('Haley 的接收器已经能用。你手上的材料够做一件已知蓝图，这就做，还是先存着？',
         '做一件试试，想知道换了装备有什么变化|留给后面见到的蓝图，想多看几项再选', 'f b', 'DUST_ROUTE DUST_ACH'),
        ('材料只差一样就能做出看中的装备。你先去凑齐，还是用当前装备再走一段？',
         '先凑齐，想把这张蓝图做完|接着走，碰巧拿到缺的材料再做', 'c g', 'DUST_PC DUST_WALK'),
    )),
    ('技能宝石怎么花', '区分即时成长、试玩法和长期分配。', (
        ('第一次能加技能宝石，你会先选眼下最想补的属性，还是先看看几个属性怎么分？',
         '眼下缺什么就先补什么|把几栏都看明白，再定先加哪项', 'g b', 'DUST_ACH DUST_PC'),
        ('Fidget 的招式已经试过了。下一颗宝石你更想给她，还是先把 Dust 的体力补上？',
         '先给 Fidget，想多用用她这套玩法|先补 Dust 的体力，继续往没走过的地方看', 'i g', 'DUST_ACH DUST_PC'),
        ('刚拿到一颗宝石，再走几步就是新地图入口。你会先停下来分点，还是进新图后再看？',
         '先打开面板，把这点用掉|先看看新图带来什么，再决定补哪项', 'q f', 'DUST_ACH DUST_ROUTE'),
    )),
    ('村民委托排个先后', '观察人物牵挂、顺路安排和资源积累。', (
        ('Moska 想找 Sarahi，Abadis 森林还有自己的主线。你进森林后先找便条，还是先走主线？',
         '先找便条，想早点带消息回村|先走到主线目的地，回程再找', 'r q', 'DUST_SIDE DUST_WALK'),
        ('Fale 又要一批材料。现有的材料也能留着做装备，你想优先留给哪边？',
         '先凑给 Fale，想看这串差事接下来是什么|先留给自己，想做手上那张装备蓝图', 'q b', 'DUST_SIDE DUST_ACH'),
        ('在 Mudpot 听说 FloHop 的事，原来要走的路也开着。你会先停下来问清楚吗？',
         '问清楚，想知道 Mudpot 又发生了什么|先把来这里的事做完，再回来帮忙', 'r q', 'DUST_ROUTE DUST_SIDE'),
    )),
    ('挑战场里的星星', '区分成绩、练习与发现。', (
        ('第一次看到挑战场入口，主路也能继续。你现在进去试一轮吗？',
         '进去，想知道自己第一次能拿几颗星|先走主路，熟悉游戏以后再来', 'k w', 'DUST_PCPLAY DUST_ACH'),
        ('挑战场差一颗星就满了。你现在再来，还是换一个没做过的挑战？',
         '再来，想把这一关练到满星|换一关，想看看新场地给什么题目', 't w', 'DUST_ACH DUST_PCPLAY'),
        ('已经有一场拿到四星。接下来你想找其余挑战场，还是回去做一条还没结尾的支线？',
         '再找一个挑战场，想收齐四星|回去做支线，想知道那位村民后来怎样', 'c s', 'DUST_ACH DUST_SIDE'),
    )),
    ('开笼还是继续赶路', '观察可选收藏和当前旅程的优先顺序。', (
        ('看到朋友笼时手里正好有钥匙，附近也见过没开的箱子。你想先开哪个？',
         '开笼，想知道这回遇见谁|先开箱，想看看里面的东西能不能用上', 'r g', 'DUST_ACH DUST_PCPLAY'),
        ('已经救出几位朋友了。路过避风港，你先进去看看他们，还是去没探索完的区域？',
         '进去看看，想知道已经救了哪些朋友|继续去新区域，想见眼下没碰到的人', 'c w', 'DUST_ACH DUST_PCPLAY'),
        ('朋友笼还差几位，附近正好有段没走过的地形。你先找漏掉的人，还是先走新路？',
         '先查漏的朋友，想让避风港再热闹一点|走新路，不想预先决定会找到什么', 'c w', 'DUST_ACH DUST_PCPLAY'),
    )),
    ('从一路同行记起', '回顾叙事和同伴如何留在记忆中。', (
        ('回想 Dust 刚遇见 Ahrah 和 Fidget，你更想重听谁开口？',
         'Ahrah，想再听它怎样引 Dust 往前|Fidget，最记得她刚出现时那股劲', 's a', 'DUST_PC DUST_ROUTE'),
        ('在 Archers’ Pass 那段已经见完 Haley 了。说起这趟，更愿意提她这个人，还是上山找她的过程？',
         '提 Haley，想起那段对话和她的工作|提上山，记得自己怎样找到铁匠的', 'r p', 'DUST_ACH DUST_WALK'),
        ('回想从 Aurora 村走进 Abadis 森林，你更愿意重温村里的那番托付，还是头一次看到森林？',
         '村里那番话，最记得人物为什么着急|刚看到森林，最记得换地方的感觉', 's a', 'DUST_ROUTE DUST_SIDE'),
    )),
    ('给谁留下一段支线', '回顾在意的人物感受与完成手头目标。', (
        ('做过 Bopo 想看雪的委托后，你更记得找雪那趟，还是带回雪见到 Bopo？',
         '找雪那一趟，记得为了一个愿望走到那么远|带回给 Bopo，最想看他的反应', 'w r', 'DUST_ACH DUST_SIDE'),
        ('把关于 Sarahi 的便条带回去时，哪一点更让你想再玩这段？',
         '森林里终于发现便条|回去让 Moska 知道发生了什么', 'p r', 'DUST_SIDE DUST_WALK'),
        ('做完 Fale 的一串材料委托后，你更愿意回忆怎么凑齐的，还是最后跟他说完话的那一刻？',
         '怎么凑齐，路上顺手攒的材料终于派上用场|交完最后一件，想起这个人的事终于有结尾', 'y s', 'DUST_ACH DUST_SIDE'),
    )),
    ('探索时会记住什么', '回顾操作进步、解开落差和场景氛围。', (
        ('用二段跳回到以前够不到的地方，你记得最清楚的是跳过去那一下，还是看到新平台的那一眼？',
         '跳过去那一下，操作突然顺了|站稳后的那一眼，终于看到平台另一边', 't w', 'DUST_PCPLAY DUST_ROUTE'),
        ('打过几轮挑战场后，四星结算和中途找到节奏，你更想再体验哪个？',
         '四星结算，想知道这一轮能把分打成什么样|找到节奏，想再体会手上终于顺起来', 'k t', 'DUST_PCPLAY DUST_ACH'),
        ('走过 Sorrowing Meadows 后，你更容易记住从哪里通出去，还是那片地方的颜色和声音？',
         '记住地图，想起自己怎么从陌生走到熟悉|记住氛围，愿意再走一趟看看', 'p a', 'DUST_ROUTE DUST_PC'),
    )),
    ('再开一回存档', '用具体存档目标核对长期兴趣。', (
        ('进过避风港后，再打开存档，你更想先去找遗漏的朋友，还是重过那段印象最深的剧情？',
         '把遗漏的朋友一个个找出来|从记得的剧情前重新走一遍', 'c s', 'DUST_ACH DUST_PCPLAY'),
        ('攒过材料、也在几个场地跑过挑战。下次回来，你更想做没做过的蓝图，还是刷一场还没满星的？',
         '找张还没做过的蓝图，试试新的装备|挑一场熟悉的挑战，把欠的一颗星拿了', 'b k', 'DUST_ACH DUST_PC'),
        ('通关后想起早期的 Aurora 村和还没逛完的旧地图。你会为哪个重开游戏？',
         '再进村听听当初那些熟人的话|带着后期动作探没进去过的角落', 'h w', 'DUST_ROUTE DUST_PCPLAY'),
    )),
]


PACKS = [pack('dustpc284', '尘埃：幸福的尾巴', ['steam-236090'],
              'Dust: An Elysian Tail 的 Steam Windows 单人本体',
              [three_situations(number, topic, purpose, *scenarios)
               for number, (topic, purpose, scenarios) in enumerate(SCENES, 1)],
              notes=('民间多种中文译名供地图搜索，PC 题面人名沿用英文原名。',
                     '只取原作已证实的场景；挑战场、朋友笼和村民支线都可换题。'))]
