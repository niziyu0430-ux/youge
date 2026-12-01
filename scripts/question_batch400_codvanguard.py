"""Call of Duty: Vanguard, Sledgehammer's native Steam Windows edition (app 1985820)."""

from question_authoring import pack, source, three_situations


STORE = 'https://store.steampowered.com/app/1985820/Call_of_Duty_Vanguard/'
OFFICIAL = 'https://www.activision.com/games/call-of-duty/call-of-duty-vanguard'
STORY = 'https://www.callofduty.com/en/blog/2021/10/call-of-duty-vanguard-campaign-behind-the-scenes-details'
PLAY = 'https://www.youtube.com/watch?v=MESgtsh4hEI'

SOURCES = [
    source('VG21_PC', 'Activision 与 Steam · Windows 独立 Vanguard', STORE, 'official_store',
           '原生 PC 本篇，同名战役、多人及僵尸有专属入口；不采用 HQ 的其他作品。'),
    source('VG21_STORY', 'Sledgehammer 官方幕后 · 凤凰计划与队伍',
           STORY, 'developer', '序章以小队与 Project Phoenix 打开，通过各人物往事说明他们怎样会合。'),
    source('VG21_POL', 'Sledgehammer 官方介绍 · 波琳娜·彼得罗娃',
           'https://www.callofduty.com/blog/2021/08/call-of-duty-vanguard-gamescon-polina-petrova-campaign',
           'developer', '斯大林格勒、与家人的开场和数个可辨识段落；只写角色和画面。'),
    source('VG21_RUN', '正式 PC 全战役实录 · 可见章节、回忆和结尾', PLAY,
           'firsthand_gameplay_reference', '核对凤凰、汤加、中途岛、托布鲁克、Lady Nightingale 和最终场景。'),
    source('VG21_UI', '正式 PC 全战役实录 · 菜单、存档和难度', PLAY, 'firsthand_gameplay_reference',
           '章节列表、续当前进度和自己选择游戏难度，问重看和普通体验。'),
    source('VG21_PORTRAITS', 'Activision 官方商品 · 多人角色和独立入口', OFFICIAL, 'developer',
           '多人有各自的干员外观与个人资料，主体另有单人战役和僵尸。'),
    source('VG21_DARK', 'Treyarch 实装介绍 · Der Anfang',
           'https://www.callofduty.com/au/en/blog/2021/10/call-of-duty-vanguard-zombies-dark-aether-next-chapter',
           'developer', '公开初发僵尸玩法的 Der Anfang 以及该模式的历史背景与美术。'),
    source('VG21_SWAMP', 'Treyarch 实装介绍 · Shi No Numa 与 The Archon',
           'https://www.callofduty.com/en/blog/2022/08/call-of-duty-vanguard-warzone-season-five-last-stand-maps-zombies-update/',
           'developer', '公开模式包含已回归的无尽回合玩法与最后一季 The Archon；不涉及真实武器或生物。'),
]
for item in SOURCES:
    item['checked_at'] = '2026-12-01'


SCENES = [
    ('凤凰开头停在哪一幕', '真实序章和人物闪回。', (
        ('开头刚讲到凤凰计划。你先跟着队员听对白，还是看看片头把场景放在哪里？',
         '听对白，先弄清队员为什么聚到一起|多看场景，开头那几幕挺有味道', 's a', 'VG21_STORY VG21_RUN'),
        ('到《Phoenix》之后要切到别人的往事。你重看小队的开场，还是开始认新一位角色？',
         '回去看小队，先把几个名字认清|看新角色，想知道加入之前的故事', 'c w', 'VG21_STORY VG21_RUN VG21_UI'),
        ('已有第一个故事档。你续下一章，还是先回开头听之前漏听的两句对白？',
         '续下一章，想让这一晚往前走些|回去听，第一遍见人太多还没记全', 'q s', 'VG21_STORY VG21_UI'),
    )),
    ('波琳娜的两段故事', '斯大林格勒家人开头与后续回访。', (
        ('波琳娜在斯大林格勒开场见到家人。你多看一会家里的对白，还是往后接城市那段？',
         '先听家里对白，想看看她平时是怎样的人|接城市那段，想了解这章怎么开始变调', 's a', 'VG21_POL VG21_RUN'),
        ('玩过《Lady Nightingale》后，你想回去重看波琳娜早期的一天，还是继续小队后面的章节？',
         '回早期，知道后来之后想重看一遍|续小队，更惦记现在的局面', 's q', 'VG21_POL VG21_RUN VG21_UI'),
        ('回斯大林格勒，光线刚变，波琳娜的下一段对白也开始了。你注意哪边？',
         '看光线，前后两段像不同城市|多听波琳娜，想把那两句话记住', 'a s', 'VG21_POL VG21_RUN'),
    )),
    ('回哪位队员的旧事', '按实装战役区分韦德、卢卡斯与亚瑟。', (
        ('章节里中途岛是韦德的故事，托布鲁克是卢卡斯的故事。今晚你挑哪一条重看？',
         '看韦德，熟角色当时的选择想弄明白|看卢卡斯，他和别人的开头差得很多', 'r w', 'VG21_STORY VG21_RUN VG21_UI'),
        ('想回亚瑟的汤加章节。你从他的开场重看，还是保留进度先看另一位队员过去的事？',
         '回亚瑟，想把他为什么带队看清|往后接，暂时更好奇另一位', 's w', 'VG21_STORY VG21_RUN VG21_UI'),
        ('先看韦德的中途岛，还是回卢卡斯的北非开篇？游戏时间只够一章。',
         '中途岛，想重看那段的场面和声音|北非开篇，想重新听几个人第一次讲话', 'a s', 'VG21_STORY VG21_RUN'),
    )),
    ('战役菜单如何续这一晚', '独立章节与难度可比较。', (
        ('单人菜单还停在上回的检查点。你从这里续，还是重开刚通过的《Operation Tonga》？',
         '续上回，人物对话正看到一半|回汤加，喜欢一口气重看整段开场', 'q h', 'VG21_UI VG21_RUN'),
        ('重玩一个熟章时，你保留普通难度把故事看全，还是去菜单换更高一档？',
         '普通，把错过的对白和场景看清|挑高一档，想比较同章的节奏', 's t', 'VG21_UI VG21_RUN'),
        ('时间只够玩一段。你续上回的章节，还是从清单跳回已经能开的熟段？',
         '续上回，想继续推进故事|挑熟的，可以直接找最喜欢的一幕', 'q h', 'VG21_UI'),
    )),
    ('小队回到同一条线', '回忆后战役如何回到同一组人物。', (
        ('几位队员的往事看完，小队又回到同一幕。你停一下理人物关系，还是直接看后面？',
         '先理关系，刚有几条线串起来|接后面，最想看看小队会去哪里', 'p q', 'VG21_STORY VG21_RUN'),
        ('最终章已经过了。你重看几位队员后段的对话，还是开原来的第一场回忆？',
         '重看后段，想听听他们意识到什么|开第一场回忆，看看当初没注意的人', 's c', 'VG21_UI VG21_RUN'),
        ('看到凤凰计划的题材又出现。你接着看收尾，还是回到记得最牢的一章重新开始？',
         '接结尾，想知道这条线最后怎样|回旧章，里面的人我还想再看一次', 'q h', 'VG21_STORY VG21_RUN VG21_UI'),
    )),
    ('这回开哪张僵尸模式', '公开独立地图和单人替代。', (
        ('僵尸菜单有 Der Anfang 和 Shi No Numa。你继续熟地图，还是试一回经典回合的沼泽？',
         '回熟地图，今天想从原来懂的地方开|开沼泽，想试另一种回合和画面', 'h i', 'VG21_DARK VG21_SWAMP'),
        ('朋友可以一起开 The Archon。你想看看这张后期地图，还是陪他回第一张熟图？',
         '看 The Archon，还没一起看过这一部分|回熟图，先一起复习以前玩过的', 'w o', 'VG21_SWAMP VG21_DARK'),
        ('只玩单人剧情时，你先继续波琳娜的章节，还是去已经通过的汤加重看一次？',
         '先续波琳娜，她的后面等着看|回汤加，这里的开局一直记得', 's a', 'VG21_POL VG21_RUN VG21_UI'),
    )),
    ('多人的角色页要不要换', '正式角色菜单和早期替换。', (
        ('在 Vanguard 的多人干员页，常用角色已经选好了。你看看新外观，还是用这套直接玩？',
         '看看外观，有个样式没认真翻过|直接用旧角色，想接上习惯的节奏', 'a h', 'VG21_PORTRAITS'),
        ('朋友也喜欢同一位 Vanguard 干员。你想看看另一个人的外观，还是一起用记得住的组合？',
         '换个角色，也想记住没试过的人|按原先的来，朋友一眼就能认出来', 'i o', 'VG21_PORTRAITS'),
        ('一直只玩战役，第一次切到卢卡斯。你先留意他与亚瑟的形象差别，还是先听他开头说什么？',
         '看形象，想像不同人物怎样出场|听说话，跟着声音认人比较快', 'a s', 'VG21_STORY VG21_RUN'),
    )),
    ('这一晚只够再做一件事', '模式和剧情的最后入手点。', (
        ('已经看完一幕中途岛。你从菜单读下一段队员的往事，还是开旧章听完整的韦德早期对白？',
         '读下一段，想在不同角色间接着看|回去听韦德，这个人的事刚好有点惦记', 'w s', 'VG21_STORY VG21_RUN VG21_UI'),
        ('朋友在僵尸模式等着，你的战役也快看完一章。先完这一章，还是现在加入？',
         '先完一章，想把这段收好|现在加入，大家有空的时候比较少', 'q o', 'VG21_UI VG21_DARK'),
        ('只够再开一小段。你进凤凰序章重看合流，还是保留存档等下一次往下玩？',
         '重看序章，喜欢那几个人最早同框|停在当前，等有时间一起看下段', 's h', 'VG21_UI VG21_STORY'),
    )),
    ('谁的一段往事留下来了', '实装人物回忆。', (
        ('玩完 Vanguard 后，你最记得波琳娜的家人开场，还是几位队员终于同框的一次？',
         '记得家人，那一幕感觉人物有了日常|记得同框，前面各自的故事终于碰上', 's o', 'VG21_POL VG21_STORY VG21_RUN'),
        ('说起亚瑟的汤加篇，你更记得角色开口的样子，还是游戏切换地点时的画面？',
         '记得亚瑟，语气和别人不一样|记得画面，进新段落时落差挺大', 's a', 'VG21_STORY VG21_RUN'),
        ('从中途岛到托布鲁克，印象更深的是韦德与卢卡斯的不同，还是两节场景完全换了样子？',
         '记得那两位，有几句话一听就能区分|记得场景，每换一个地点都想多看看', 's a', 'VG21_STORY VG21_RUN'),
    )),
    ('愿意怎样重看一章', '用已有章节选择与游戏难度回忆。', (
        ('回想旧战役，你更想从凤凰开头把段落连起来，还是在章节页直接去《Lady Nightingale》？',
         '从开头串起来，几个人的关系才连贯|直接回那一章，想重看波琳娜的那一刻', 'q s', 'VG21_STORY VG21_POL VG21_UI'),
        ('重玩同一章时，最舒服的是用熟难度顺过一遍，还是换一档自己熟悉新节奏？',
         '喜欢熟难度，能专心听那些台词|喜欢试另一档，熟场景也有新感觉', 'h t', 'VG21_UI'),
        ('看到游戏停在原检查点，你更喜欢能马上接下去，还是打开旧档选一处没留意的对白？',
         '喜欢接得上，记得剧情停在哪|喜欢找漏掉的对白，重玩时能懂更多', 'h c', 'VG21_UI VG21_RUN'),
    )),
    ('换到其他模式的记忆', '可回合作与主线而非事后评价能力。', (
        ('尝试过初发的 Der Anfang 和回合沼泽，你更记得气氛的区别，还是手里玩熟的一张图？',
         '记得气氛，一进场景就分得出来|记得熟图，之后总想再来一次', 'a h', 'VG21_DARK VG21_SWAMP'),
        ('想起多人干员页，你更想念自己留的外装，还是和朋友临时换人的时候？',
         '想念外装，已经按自己的意思搭过|想念一起换人，几个朋友会互相认', 'a o', 'VG21_PORTRAITS'),
        ('只看过战役的你，更记得一位队员的往事，还是最后把这些人汇到一起的结构？',
         '记得往事，那个人到现在还很清楚|记得合流的结构，重新看时才会发现几条关系', 's p', 'VG21_STORY VG21_RUN'),
    )),
    ('再开Vanguard会先按哪里', '收尾有多个可回访的入口。', (
        ('再回来，你想去沼泽多玩一轮，还是回亚瑟刚带队的那一段？',
         '开沼泽，想重温以前玩熟的短局|回亚瑟，想重新看几段小队关系', 'h s', 'VG21_SWAMP VG21_STORY VG21_UI'),
        ('给朋友看一段最记得的 Vanguard，你选中途岛的画面，还是波琳娜和家人同场？',
         '中途岛，那一节的画面记得特别清楚|波琳娜和家人，想让他知道人物从哪里来的', 'a s', 'VG21_POL VG21_RUN'),
        ('又有时间开一回，你接旧战役看完一章，还是去多人页看看很久没用过的干员？',
         '旧战役，想让这一趟有个完整结尾|看看干员，想重新认一种以前没用顺的角色', 'q w', 'VG21_UI VG21_PORTRAITS'),
    )),
]

PACKS = [
    pack('codvanguardwindows', '使命召唤：先锋', ['steam-1985820'],
         'Sledgehammer 的 Windows Steam 独立本篇，使用真实战役人物、章节、本作模式和游戏内菜单。',
         [three_situations(number, title, purpose, *variants)
          for number, (title, purpose, variants) in enumerate(SCENES, 1)],
         notes=('独立 Vanguard 条目；无 HQ、旧版华沙或其他程序，合作及额外模式都有普通剧情替换。',)),
]
PACKS[0]['sources'] = SOURCES
