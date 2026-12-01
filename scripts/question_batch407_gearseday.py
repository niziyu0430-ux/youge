"""《战争机器：事变日》Windows 正式本体专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source('EDAY2026_CN', 'Xbox Game Studios Steam 简中说明与 Windows 本体',
           'https://store.steampowered.com/app/3010850/Gears_of_War_EDay/?l=schinese&t=1791244800', 'official_store',
           '3010850，事变日与兽潮围攻用语，卡洛纳、马可斯、多姆及 Steam 简中社区通称。'),
    source('EDAY2026_LIVE', 'Xbox 与 The Coalition 正式发售和探索说明',
           'https://news.xbox.com/en-us/2026/10/06/gears-of-war-e-day-global-launch-tips-guide/', 'official_release',
           '正式 Windows 发售，卡洛纳的岔路、平民支线、按响声找收集品、罐头及小队撰写的物品文字。'),
    source('EDAY2026_CITY', 'The Coalition 主创谈卡洛纳及故事起点',
           'https://news.xbox.com/en-us/2026/06/07/gears-of-war-eday-direct-xbox-games-showcase-2026/', 'developer',
           '整个故事发生于卡洛纳的三天，马可斯与多姆，Bravo 新成员以及体育场、海边和密集住宅。'),
    source('EDAY2026_STORY', 'The Coalition 战役角色及声音访谈',
           'https://news.xbox.com/en-us/2026/09/04/gears-of-war-e-day-campaign-brotherhood-and-hope-in-a-hopeless-world-official-xbox-podcast/', 'developer',
           '卡洛纳的居民、战役人物、支线与声音设计，兄弟关系和城市演出。'),
    source('EDAY2026_ACH', 'Xbox 官方战役成就与收集范围',
           'https://news.xbox.com/en-us/2026/09/09/plan-for-emergence-day-today-with-the-full-gears-of-war-e-day-achievements-list/', 'developer',
           '五幕战役、训练营、所有支线与收集、单人和合作完成进度，以及普通战役收藏和补给记录项目。'),
    source('EDAY2026_UI', 'The Coalition 完整辅助功能说明',
           'https://www.gearsofwar.com/en-us/support/', 'official_product',
           '战役可暂停，通行提示分音频与画面，字幕可显示说话人，可分别调整环境声、对白和战役镜头晃动。'),
    source('EDAY2026_BADGES', 'The Coalition 公开正式多人和奖励规则',
           'https://www.gearsofwar.com/en-us/news/multiplayer/', 'developer',
           '成就称号、战役成就解锁部分角色，兽潮围攻与对战，徽章、名号、姿势和兵营。'),
    source('EDAY2026_FOOT', 'Gears of War: E-Day 零售 PC 第一幕实玩',
           'https://www.youtube.com/watch?v=ruS63-pEPdo', 'gameplay',
           '卡洛纳的首幕，一起走过街区的马可斯、多姆、玛格斯与卢卡斯。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('arrive', '用游戏允许的开篇入口安排新的一局。', (
        ('初进事变日，训练营和战役都能选。先找回老手感，还是直接看卡洛纳的开场？', '先去训练营找手感|直接进第一幕', 't s', 'EDAY2026_ACH EDAY2026_FOOT'),
        ('第一幕回到卡洛纳。今晚你先自己看个开头，还是等朋友一起进战役？', '现在开，自己看个开头|约朋友一起进第一幕', 'w o', 'EDAY2026_CN EDAY2026_ACH EDAY2026_FOOT'),
        ('只打过兽潮的朋友来玩。你想拉他进战役看卡洛纳，还是一起开他熟悉的围攻？', '跟他打战役，补上开头|先一起玩熟悉的兽潮', 's o', 'EDAY2026_CN EDAY2026_BADGES'),
    )),
    ('detour', '在卡洛纳的选路中观察对眼前剧情与城市的兴趣。', (
        ('主路旁拐进居民区能碰到一段支线。先进去看看，还是跟上 Bravo？', '拐进去看居民区那段|先跟主线队伍走', 'w q', 'EDAY2026_LIVE EDAY2026_CITY'),
        ('卡洛纳的平民支线亮了。只剩一小会儿，你留给旁人的故事，还是主线？', '看看这些居民后来怎样|接上 Bravo 的那段主线', 's q', 'EDAY2026_LIVE EDAY2026_STORY'),
        ('已经知道两条街都通往同一个战役目标。你走来过的路，还是换一段没见过的街景？', '走来过的路，接着原计划|绕进我还没见过的街', 'h w', 'EDAY2026_LIVE EDAY2026_CITY'),
    )),
    ('keepsakes', '在真的收藏线索里选择探索、读物或留给后续。', (
        ('走进卡洛纳的一栋楼，听到收集品提示音。你就地找一下，还是先跟大家走？', '听着提示，把物件找出来|先跟小队，回头再补', 'c o', 'EDAY2026_LIVE'),
        ('捡到那罐汤后有一段文字。你会当场看完，还是留到一幕结束后再翻？', '现在就看它为什么留在这|先走完这幕再翻收藏', 's q', 'EDAY2026_LIVE EDAY2026_ACH'),
        ('一幕里的收藏还差一项，小队的附加任务也没做完。今天先补哪一个？', '找那一件漏过的物品|把这幕剩的支线补完', 'c q', 'EDAY2026_LIVE EDAY2026_ACH'),
    )),
    ('presentation', '在实际设置与城市场景间选择更适合自己的观看方式。', (
        ('Bravo 好几个人接着说话。你先开字幕里的说话人名字，还是把对白调大一点？', '开名字，知道是谁在说|提高对白音量', 's f', 'EDAY2026_UI EDAY2026_FOOT'),
        ('卡洛纳震动那段看得眼累。你想降低战役镜头晃动，还是先暂停歇一会儿？', '把镜头晃动调低再玩|先暂停休息', 'f h', 'EDAY2026_UI EDAY2026_CITY'),
        ('夜里回卡洛纳听不清人物。你用午夜音效预设，还是开带背景的字幕？', '试试小声时的午夜音效|开字幕背景，把字看清', 'h s', 'EDAY2026_UI EDAY2026_CITY'),
    )),
    ('navigation', '根据不同游戏提示选择怎样读卡洛纳的空间。', (
        ('住宅区几条路看着都能走。你开视觉引导看主路，还是先顺着街景绕一圈？', '开视觉引导走主线|先凭路边的样子认路', 'q w', 'EDAY2026_UI EDAY2026_LIVE EDAY2026_CITY'),
        ('卡洛纳的战役支持声音引路。夜景里你更愿意听提示，还是看路线标记？', '听提示声认方向|开画面里的引导线', 'f y', 'EDAY2026_UI EDAY2026_STORY'),
        ('靠近支线又响了收集提示。你先弄清这是什么声，还是按提示去看支线？', '先找收集音从哪传来|先去做已经发现的支线', 'p q', 'EDAY2026_LIVE'),
    )),
    ('done', '由战役给的目标或奖励决定下一段时间。', (
        ('打完一幕得了新的战役成就。你先去看看解锁的人物，还是趁剧情熟接下一幕？', '先看新解锁的人物|接下一幕看故事', 'c s', 'EDAY2026_ACH EDAY2026_BADGES'),
        ('今晚只有一段时间。先回卡洛纳找硬壳箱，还是继续没玩过的战役？', '回走过的街，补一个硬壳箱|沿时间线接一段新故事', 'c s', 'EDAY2026_LIVE EDAY2026_ACH'),
        ('打完一局兽潮赚到硬币。你想在兵营换一件现成的，还是先存着等喜欢的姿势？', '换当前最顺眼的外观|把硬币留给之后想要的姿势', 'a c', 'EDAY2026_BADGES'),
    )),
    ('pace', '把不同长度的单人或合作体验安排给自己。', (
        ('第一幕临近收尾，你还有晚上最后一会儿。走完这一幕，还是留到下回整段继续？', '把这一幕走完再下线|下回状态好再往下走', 'q h', 'EDAY2026_ACH EDAY2026_UI EDAY2026_FOOT'),
        ('一遍看完五幕了。下次你想挑战更高难度，还是先回去收齐卡洛纳的物件？', '试高一档重玩一幕|把卡洛纳收藏补齐', 't c', 'EDAY2026_ACH EDAY2026_LIVE'),
        ('朋友想一起把五幕打完，你单人还有收藏没补。这个晚上先留给哪边？', '和朋友从他们的进度玩起|先补自己存档里的收藏', 'o c', 'EDAY2026_ACH EDAY2026_LIVE'),
    )),
    ('bravo', '选自己对剧情人物或城市的跟进方式。', (
        ('第一幕刚认识玛格斯和卢卡斯。接着玩时，你会留意新队友，还是先看马可斯和多姆？', '先听新队友说话|先追马可斯和多姆', 'w r', 'EDAY2026_CITY EDAY2026_FOOT'),
        ('进城后听了几段短对话。你会给短对话也打开字幕，还是让它留在背景里？', '开短对话字幕，少漏两句|让声音自然地留在背景', 's a', 'EDAY2026_UI EDAY2026_STORY'),
        ('第一次听小队给怪物起绰号，你会留神他们怎么叫，还是多看两眼设计的样子？', '记住队友临时取的名字|看看怪物到底长什么样', 'o a', 'EDAY2026_CITY EDAY2026_FOOT'),
    )),
    ('city', '回想卡洛纳的具体场景与人物信息。', (
        ('回想卡洛纳，先浮现的是体育场和旧街区，还是小队走到哪儿都在说话？', '记得体育场和住人的街区|记得队员路上那几句', 'a o', 'EDAY2026_CITY EDAY2026_STORY'),
        ('那罐汤还记得吗？有意思的是它居然是收藏，还是一件杂物能讲出城里的生活？', '没想到汤罐头也算收藏|从一罐汤想起居民的生活', 'c s', 'EDAY2026_LIVE'),
        ('支线里遇到的居民，给你留下的是一个小故事，还是卡洛纳还有很多角落能走？', '记得他们遇上的麻烦|记得城市还有没逛过的路', 's w', 'EDAY2026_LIVE EDAY2026_STORY'),
    )),
    ('friends', '回想 Bravo 的关系或与搭档玩的经历。', (
        ('说到事变日里的马可斯和多姆，最记得的是刚见面那个劲儿，还是后来配合越来越顺？', '刚开始两人还有些拧|两个人慢慢又成了搭档', 'r o', 'EDAY2026_CITY EDAY2026_STORY EDAY2026_FOOT'),
        ('俩人打完战役，你更想说终于把五幕打通，还是还想和这位搭档玩别的？', '终于一起把五幕走完|还想约搭档继续玩', 'q o', 'EDAY2026_ACH'),
        ('自己打到后面，Bravo 给你留下的是新面孔讲的事，还是老搭档慢慢和好？', '新加入的人也有自己的故事|马可斯和多姆渐渐走近', 'w r', 'EDAY2026_CITY EDAY2026_STORY'),
    )),
    ('recognize', '回想声画、辅助提示或专属奖励。', (
        ('再想起卡洛纳过场，你先记得街上的灯影，还是走近物件那一声提示？', '城市换着明暗的样子|听到提示就想去找东西', 'a c', 'EDAY2026_LIVE EDAY2026_CITY'),
        ('五幕打完亮的成就里，你更在意记住城里发生的事，还是补全那排记录？', '那几幕让我记住了卡洛纳|一项项把现在缺的补齐', 's c', 'EDAY2026_ACH'),
        ('换了新的称号。你想留着它，是因为记得怎么拿到的，还是觉得和人物配着好看？', '记得为它做完的目标|喜欢这些装饰摆在一起', 'q a', 'EDAY2026_BADGES'),
    )),
    ('return', '回想重新打开事变日时真正指向的体验。', (
        ('再开事变日，你更想跟着最初的 Bravo 看城市，还是把熟悉那一幕玩顺一点？', '回去看 Bravo 当初的样子|把玩熟的一幕走得更顺', 'r t', 'EDAY2026_CITY EDAY2026_ACH EDAY2026_FOOT'),
        ('在兵营见到新称号时，你更想用一起打完战役拿的，还是选自己最喜欢的一条？', '挂上常和伙伴一起拿到的称号|选名字最有我个人味道的称号', 'o a', 'EDAY2026_BADGES EDAY2026_ACH'),
        ('通关后想推荐给朋友，你会先说布满生活痕迹的卡洛纳，还是一开始不对付的那两个人？', '先讲城市像真的住过人|先讲马可斯和多姆这一路', 'w s', 'EDAY2026_CITY EDAY2026_STORY'),
    )),
]


PACKS = [pack(
    'gearsedaypc', '战争机器：事变日', ['steam-3010850'],
    'The Coalition 2026 年 Windows 正式本体的卡洛纳战役及首发可玩的共用界面与模式。',
    [three_situations(index, key, purpose, *variants)
     for index, (key, purpose, variants) in enumerate(SCENES, 1)],
    notes=('仅使用 Windows 正式发行的本体内容，普通战役玩家在每题位都能答到实际经历。',
           '不需要高级版、限时联动奖励或系列前作存档。'))]
PACKS[0]['sources'] = SOURCES
