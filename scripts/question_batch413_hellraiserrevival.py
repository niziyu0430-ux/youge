"""《猛鬼追魂：复苏》Windows 正式本体专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source('HELLREV2026_PC', 'Saber Steam 简中本体与正式人名',
           'https://store.steampowered.com/app/1551980/Clive_Barkers_Hellraiser_Revival/?l=schinese', 'official_store',
           '2026 年 Windows 本体，简中艾登、桑妮和创世之匣。'),
    source('HELLREV2026_FAQ', 'Saber 本体正式发行资料',
           'https://support.saber.games/hc/en/clive-barker-s-hellraiser-revival/articles/clive-barker-s-hellraiser-revival-faq-1', 'official_product',
           'Windows 本体、单人、2026-10-08 发售及原版玩法。'),
    source('HELLREV2026_12', 'Saber 正式 1.2 更新说明',
           'https://support.saber.games/hc/en/clive-barker-s-hellraiser-revival/articles/november-3-2026-update-1-2-15', 'official_release',
           '高对比、难度音效、佐拉店铺、利维坦模型可查视角或转动机关。'),
    source('HELLREV2026_13', 'Saber Windows 正式 1.3 更新说明',
           'https://support.saber.games/hc/en/clive-barker-s-hellraiser-revival/articles/november-25-2026-update-1-3-18', 'official_release',
           '自动存档、读取存档、道具整理、保险箱钥匙和 Librarian 成就。'),
    source('HELLREV2026_PLAY', 'PC 零售版本体实玩及分段路线转录',
           'https://www.powerpyx.com/clive-barkers-hellraiser-revival-100-walkthrough/', 'gameplay',
           '公寓序章、多次回迷宫、佐拉、马洛雕像、换装界面、桌面资料及最终选择。'),
    source('HELLREV2026_NOTES', '零售版本体笔记实查',
           'https://www.powerpyx.com/clive-barkers-hellraiser-revival-all-collectible-locations-guide/', 'gameplay',
           '猩红教会档案、马洛的笔记、地图内可错过的收集、背包扩容、商店的可选物件。'),
    source('HELLREV2026_VIDEO', '正式本体 PC 实玩地图与谜题',
           'https://www.youtube.com/watch?v=OG5XmRV2tBs', 'gameplay',
           '公寓和迷宫的切换、利维坦模型、高难度、猩红教会及各次回迷宫。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('open', '从艾登的序章或猩红教会早段选择具体注意力。', (
        ('艾登在公寓拿到创世之匣。你先看看它的纹样，还是跟上桑妮？', '先看清这个匣子的几个面|先跟桑妮把开场接下去', 'p s', 'HELLREV2026_PC HELLREV2026_PLAY'),
        ('序章第一次进迷宫。你先看它和刚才公寓的差别，还是沿着桑妮的方向走？', '先多看一眼两边的布置|跟她去下一个地方', 'a s', 'HELLREV2026_PLAY HELLREV2026_VIDEO'),
        ('猩红教会门厅有几块牌子。你会读一遍，还是先追主线里的去向？', '先读墙上的牌和文字|先弄清主线要我去哪里', 'p q', 'HELLREV2026_NOTES HELLREV2026_PLAY'),
    )),
    ('model', '在各自实际出现的超现实物件上选择试手或查线索。', (
        ('第一次转创世之匣，你会多试几下看反馈，还是先找场景给的提示？', '先试两下，看画面怎么动|先看看周边提示我做什么', 't p', 'HELLREV2026_PLAY HELLREV2026_VIDEO'),
        ('利维坦模型能转机关，也能只转视角。你会先换角度看全，还是直接试着转？', '先换角度看清模型|先动一个部分看反馈', 'p i', 'HELLREV2026_12 HELLREV2026_PLAY'),
        ('马洛的雕像拿到一部分。你先重看手上这件，还是去找还没见过的部件？', '先看这部分的样子|先找没拿到的那部分', 'a c', 'HELLREV2026_PLAY HELLREV2026_NOTES'),
    )),
    ('letters', '在可错过的收集与角色剧情间分配进度。', (
        ('猩红教会的房间刚进门就看到笔记。你是拿起来读完，还是照主线继续？', '把文档读掉再离开|先接着看艾登去哪', 'c q', 'HELLREV2026_NOTES HELLREV2026_PLAY'),
        ('马洛留下的记录没看全。离开眼前这片区域前，你再找一份，还是先找桑妮？', '再找一份没读到的笔记|把时间留给桑妮的主线', 'c s', 'HELLREV2026_NOTES HELLREV2026_PC'),
        ('教会墙上有题字，柜里有笔记。你会先看哪边？', '看墙上的图案和字|翻柜里的笔记', 'a s', 'HELLREV2026_NOTES HELLREV2026_PLAY'),
    )),
    ('picture', '利用真正存在的对比、难度声音和保存界面定位体验。', (
        ('主菜单里有高对比选项。你先试试界面好不好读，还是保留原样进迷宫？', '开一下高对比试试|保持原样先进迷宫', 'f a', 'HELLREV2026_12 HELLREV2026_PLAY'),
        ('开新档经过难度页，移过去还有音效。你选平常那档，还是向上试一档？', '在熟悉的难度看剧情|试一局更有压力的难度', 'h t', 'HELLREV2026_12 HELLREV2026_VIDEO'),
        ('在艾登的楼里看到保存标记。你留着今晚到这里，还是再进一次迷宫？', '在保存过的位置收尾|再走一段迷宫看看', 'h w', 'HELLREV2026_13 HELLREV2026_PLAY'),
    )),
    ('pack', '从早期背包、稍后交易和收集安排中作选择。', (
        ('进新区域前，背包只剩几个位置。你会先把现有东西理一遍吗？', '先整理，知道哪几格能用|沿主线走，需要时再看', 'y q', 'HELLREV2026_12 HELLREV2026_NOTES'),
        ('到了佐拉店里，你是先买背包容量，还是把钱留到下一间店？', '先拿扩容，省得老是理物品|留在手里，等下一次挑', 'y c', 'HELLREV2026_PLAY HELLREV2026_NOTES'),
        ('新区域找到背包扩容和可选笔记。你会先腾出空间，还是先花一会儿看文字？', '先空出能用的格子|先看看笔记里讲什么', 'y s', 'HELLREV2026_NOTES HELLREV2026_PLAY'),
    )),
    ('places', '在公寓、教会和迷宫的辨识场景中选择先看哪里。', (
        ('同一段公寓绕回来像换了模样。你会回看熟悉的门，还是去瞧刚变化的地方？', '先认认刚才走过的门|走近新变化的那边', 'p w', 'HELLREV2026_PLAY HELLREV2026_VIDEO'),
        ('迷宫里远处的利维坦像换了景别。你停下来看看，还是跟着眼前的声音走？', '停一下看那东西怎样挂在上头|沿这段声音去下一处', 'a s', 'HELLREV2026_PLAY HELLREV2026_VIDEO'),
        ('猩红教会出了大厅能看到广场。你先认真看建筑，还是直接接故事？', '绕一眼广场和入口的样子|沿故事去眼前的地点', 'a q', 'HELLREV2026_12 HELLREV2026_NOTES'),
    )),
    ('people', '根据人物明确行为形成当下的关注选择。', (
        ('桑妮刚穿过迷宫入口。你愿意先找她说过的话，还是多看艾登手上的匣子？', '跟住桑妮那边的故事|先看看匣子有怎样的变化', 's p', 'HELLREV2026_PC HELLREV2026_PLAY'),
        ('佐拉再次出现。你更想听她怎样看待艾登，还是先查这一回店里换了什么？', '多听听佐拉说的人和事|翻一下店里变了哪些物件', 's c', 'HELLREV2026_PLAY HELLREV2026_NOTES'),
        ('从猩红教会出来又看到马洛留下的文字。你会先读他的线，还是沿桑妮的线走？', '补上马洛那条线里缺的一段|跟着桑妮的进展往前', 'p r', 'HELLREV2026_NOTES HELLREV2026_PLAY'),
    )),
    ('time', '判断什么值得留在仍可追溯的当前存档里。', (
        ('读档后回到公寓入口。你会继续刚才那条路，还是先补上没看完的笔记？', '直接回到故事走到的地方|补一下刚才匆忙没读的文字', 'f c', 'HELLREV2026_13 HELLREV2026_PLAY'),
        ('路快从教会接到别处，离下线只剩几分钟。你检查这个房间，还是往下一段走？', '看一眼这片有没有漏下的东西|先走到下一段附近', 'c w', 'HELLREV2026_NOTES HELLREV2026_PLAY'),
        ('卡在模型面前，快不想转了。继续试两个角度，还是重新读附近的提示？', '再换角度看看模型本身|去看提示里漏掉什么', 't p', 'HELLREV2026_12 HELLREV2026_PLAY'),
    )),
    ('keepsake', '回想场景美术或机制在亲身体验中留下的东西。', (
        ('想起公寓和迷宫来回的画面，你先想到熟悉家具变样，还是手里匣子随着剧情变重要？', '家具认得出，地方却不对了|创世之匣一点点变重要', 'a s', 'HELLREV2026_PLAY HELLREV2026_PC'),
        ('解过利维坦模型后，你记住的是想通怎么转的一刻，还是模型本身的剪影？', '把机关的变化想通了|光打出来的模型剪影', 'p a', 'HELLREV2026_12 HELLREV2026_PLAY'),
        ('记起猩红教会那一段，你对墙上的布置印象深，还是对角落里读到的笔记？', '教会布置看着和别处不一样|角落笔记给了点背景', 'a s', 'HELLREV2026_NOTES HELLREV2026_PLAY'),
    )),
    ('remember', '回想艾登、桑妮和其他人物哪个角度更吸引自己。', (
        ('回想艾登第一回追着桑妮进迷宫，最想知道的是为什么非去不可，还是她到底去了哪？', '想知道他为何一定要追|想看桑妮接下来会去哪里', 'r s', 'HELLREV2026_PC HELLREV2026_PLAY'),
        ('佐拉出现好几次。你记得更多的是她对艾登的看法，还是每回店里的新东西？', '记得她和艾登说过的几段话|记得哪个阶段看过哪些物件', 's c', 'HELLREV2026_PLAY HELLREV2026_NOTES'),
        ('看完主线最后的选择，比较挂心的是这一回的结果，还是另一种选法会发生什么？', '只想接着理解这条结局|想弄懂没选那边的走向', 'r p', 'HELLREV2026_PLAY'),
    )),
    ('comfort', '用实际设置和收集回顾游戏表现。', (
        ('试过高对比之后，你更记得设置读起来方便，还是原来界面的暗色？', '菜单看起来更清楚|原来暗一点的感觉更合适', 'f a', 'HELLREV2026_12 HELLREV2026_VIDEO'),
        ('完整读过教会文件后，更有意思的是互相对得上，还是它们保留下来的当时口吻？', '一份能解释另一份|人物留下的语气像真的', 'p s', 'HELLREV2026_NOTES'),
        ('翻进一次旧存档，你更想找到走过的地图，还是看角色和物件留在什么样子？', '认出来上次走到哪|认出那时手头攒了哪些物件', 'w c', 'HELLREV2026_13 HELLREV2026_PLAY'),
    )),
    ('close', '回想这款本体最想重看的一部分。', (
        ('再玩《复苏》，你更想回到第一次开匣，还是第一次见公寓开始变样？', '重看创世之匣第一次动起来|重走公寓变样的那几步', 'p a', 'HELLREV2026_PC HELLREV2026_PLAY'),
        ('给朋友说起这一作，你先提房间反复换景，还是艾登为什么还在寻找桑妮？', '说熟悉房间怎么一次次变样|说艾登一路带着什么心思', 'a r', 'HELLREV2026_PC HELLREV2026_PLAY'),
        ('准备另开一局，你最想补漏读的文件，还是看看最后另一种选法？', '把之前错过的档案找出来|试试艾登的另一种收尾', 'c r', 'HELLREV2026_PLAY HELLREV2026_NOTES'),
    )),
]


PACKS = [pack(
    'hellraiserrevivalpc', '猛鬼追魂：复苏', ['steam-1551980'],
    'Saber 2026 年 Windows《猛鬼追魂：复苏》标准本体，含 1.3 已发布修订。',
    [three_situations(index, key, purpose, *variants)
     for index, (key, purpose, variants) in enumerate(SCENES, 1)],
    notes=('题目依据简中本体人物用语，聚焦道具谜题、叙事、照明美术、文档及商店。',
           '每个位置均有公寓、早期教会或基础界面可换。'))]
PACKS[0]['sources'] = SOURCES
