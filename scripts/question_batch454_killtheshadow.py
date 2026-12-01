"""《杀死影子》Windows 正式本体的 12 道主问题和 24 道替代题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("DKTIDE_STORE", "《杀死影子》Steam 简体中文正式本体",
           "https://store.steampowered.com/app/2660230/Kill_The_Shadow/?l=schinese",
           "official_store", "前警探阿光、影子、旺财、阮老爷、暗水城分裂、监狱报纸、连线和不同地区，力量、精神、魅力"),
    source("DKTIDE_LAUNCH", "坞光岚影工作室中文正式发布",
           "https://steamcommunity.com/games/2660230/announcements/detail/676254354515165195?l=schinese",
           "official_release", "2026 年 8 月 PC 正式本体，发行时间和地点"),
    source("DKTIDE_PATCH", "开发团队简中正式更新 26155156",
           "https://steamcommunity.com/games/2660230/announcements/detail/672883630592235046?l=schinese",
           "official_documentation", "阮老爷失踪案问题色、阮府二楼花坛、密室回溯"),
    source("DKTIDE_FILM", "正式发行预告实机",
           "https://www.youtube.com/watch?v=7UFzGiFYI2Y",
           "official_trailer", "像素人物和立体暗水城，影子能重现事件痕迹，人际选择有后果"),
    source("DKTIDE_BOARD", "Windows 正篇玩家的查证与连线实玩",
           "https://steamcommunity.com/id/cwfengs/recommended/2660230/?l=schinese",
           "firsthand_gameplay", "对话和收集、手动线索墙、去不同区域及回看案发现场"),
    source("DKTIDE_FISH", "Windows 正篇实玩记载",
           "https://steamcommunity.com/id/NarihisaAki/recommended/2660230/?l=schinese",
           "firsthand_gameplay", "影子碎片、回溯、好感度、猪笼城寨、鱼婶和小雄、钓鱼和打工"),
    source("DKTIDE_CITY", "Windows 玩家回顾跨区调查和章后统计",
           "https://steamcommunity.com/profiles/76561198431194817/recommended/2660230/?l=schinese",
           "firsthand_gameplay", "南北城、工厂和浮码头、霓虹唐楼、章节的全球对比与剧情树"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("newcase", "已知事件与调查方向", (
        ("庙会人挤人，阮老爷不见了。你先去哪找线头？",
         "先和在场人物聊聊|去阮府看看有没有能对上的事", "o p", "DKTIDE_STORE DKTIDE_PATCH"),
        ("听到旺财出事后，你先处理哪边？",
         "找人问一遍旺财之前的情况|看看现场有什么跟说法对得上的东西", "o p", "DKTIDE_STORE DKTIDE_BOARD"),
        ("沉船码头的旧账被人提起，你想先听什么？",
         "听附近的人说当年怎么回事|先理清眼下的事和旧账连在哪儿", "o p", "DKTIDE_STORE DKTIDE_FISH"),
    )),
    ("replay", "回溯前后的真实取舍", (
        ("影子碎片凑齐了，人物那边还没问完。你先做哪件？",
         "请影子回放当时的场面|把身边人的话再问一遍", "p o", "DKTIDE_FISH DKTIDE_BOARD"),
        ("影子重现的场面和听来的说法对不上。怎么办？",
         "再看一遍现场，找漏掉的细节|带着矛盾回去问当事人", "p o", "DKTIDE_STORE DKTIDE_BOARD DKTIDE_CITY"),
        ("在密室回溯看过一遍，另一个地点还没跑。你接着做什么？",
         "留一会找这段回放里的疑点|去新地点拿一些现实里的线索", "p w", "DKTIDE_PATCH DKTIDE_BOARD"),
    )),
    ("board", "线索墙中的候选关系", (
        ("线索墙上两条说法都说得通。你先怎么连？",
         "按已经对得上的时间连一组|先留空，再去找条外部证据", "y p", "DKTIDE_STORE DKTIDE_BOARD"),
        ("把阮老爷失踪的线索放上墙以后，你还拿不准其中一条。怎么办？",
         "先连上，看看还缺哪一环|把那条留着，先做更有把握的连接", "i y", "DKTIDE_PATCH DKTIDE_BOARD"),
        ("工厂里找到的新东西能接上旧线索。你先看哪里？",
         "先重排线索墙，看看哪段接通了|先回去听相关人物怎么说", "p o", "DKTIDE_STORE DKTIDE_BOARD DKTIDE_CITY"),
    )),
    ("docks", "码头人物与日常支线选择", (
        ("到了沉船码头，鱼婶和小雄都能聊。你为什么会先找其中一个？",
         "先找熟的人把近况问清|先找还没说过话的人听听看", "o w", "DKTIDE_FISH"),
        ("码头的事刚有眉目，这会也能去钓鱼。你怎么排？",
         "接着把手头的事问完|在水边待一会，晚点再接", "q h", "DKTIDE_FISH"),
        ("鱼婶提到的事勾起了你的兴趣，原本还打算做份短工。先做什么？",
         "留下听鱼婶说完|先把短工做了再回来", "s k", "DKTIDE_FISH DKTIDE_STORE"),
    )),
    ("district", "真实暗水城地理和线索路程", (
        ("刚走到猪笼城寨，眼前是霓虹和老楼。你会先做什么？",
         "沿着不同的楼间小路看看|找得到的人问眼下这桩事", "w q", "DKTIDE_STORE DKTIDE_CITY"),
        ("钢铁森林工厂查了一半，旧城区还有一处没去。你先去哪？",
         "把厂里这一段查到有结果|先去旧城区看看漏了什么", "q w", "DKTIDE_STORE DKTIDE_CITY"),
        ("旧城区有一处小摊你从没停过，手头还有清楚的调查方向。你会怎么走？",
         "拐过去看看摊主知道什么|先沿眼下那条线查完", "w q", "DKTIDE_STORE DKTIDE_BOARD"),
    )),
    ("attributes", "游戏界面和选择里的能力", (
        ("能给阿光加一点能力，你会先加什么？",
         "加精神，用自己喜欢的办法理线索|加魅力，碰到人时多一个聊法", "p o", "DKTIDE_STORE"),
        ("不够把两项能力都补好时，你怎么挑？",
         "先让常用的一项更顺手|补一点弱项，留住更多对话可能", "g i", "DKTIDE_STORE DKTIDE_FISH"),
        ("下一段对话还没点进去，你想先做什么？",
         "看手头还有哪些能力能用|顺着阿光当时的处境直接开口", "y r", "DKTIDE_STORE DKTIDE_FISH"),
    )),
    ("relations", "已知活动中的人物和个性", (
        ("阮太太说完了她看到的情况，你接下来想问什么？",
         "她想到的一个具体细节|她自己怎么看待老爷失踪", "p o", "DKTIDE_STORE DKTIDE_PATCH"),
        ("房国伟的说法让你想起另一条已知线索。你先做什么？",
         "回到墙上对照细节|多听两句他的理由", "p o", "DKTIDE_STORE DKTIDE_BOARD"),
        ("认识老刺头和小刺头后，还有其他可去的地方。你会怎么安排？",
         "再留一会，看看父子各自怎么看这城|先跑一处新地点，继续手上的调查", "s w", "DKTIDE_STORE DKTIDE_CITY"),
    )),
    ("oldpapers", "对现成纸面材料做出顺序选择", (
        ("陌生监狱里有旧报纸和手稿。你先读哪样？",
         "读报纸，看看当年城里怎么报道|先翻手稿，看写的人留下什么", "p s", "DKTIDE_STORE"),
        ("看完一份旧报，另一份手稿还没展开。你会怎么做？",
         "先把两份内容放在一起比对|先去找能谈起这段旧事的人", "p o", "DKTIDE_STORE DKTIDE_BOARD"),
        ("旧监狱里的一条文字线索让你想到十年前。你接下来怎么查？",
         "对照已有资料，看看能拼回哪段时间|换个地点寻一份不同视角的证据", "y w", "DKTIDE_STORE DKTIDE_BOARD"),
    )),
    ("art", "回顾不同暗水城地标", (
        ("玩完后，你会先想起暗水城的哪一处？",
         "停产工厂的大块阴影|沉船码头的水面和木板|猪笼城寨的霓虹照进老楼", "a w s", "DKTIDE_STORE DKTIDE_CITY"),
        ("说起这款的像素人物，你最有印象的是什么？",
         "他们站在立体楼道里时的样子|他们在旧城区里来来往往的样子", "a h", "DKTIDE_STORE DKTIDE_FILM"),
        ("如果只挑一个地方重新走一圈，你想挑哪？",
         "去工厂看看当时没停下看的角落|去城寨看霓虹灯和街坊", "w h", "DKTIDE_STORE DKTIDE_CITY"),
    )),
    ("reveal", "回顾城市旧案和影子", (
        ("哪次发现最容易让你记住影子的作用？",
         "让一段过去从眼前完整重现|让原先连不上的说法突然接上", "s p", "DKTIDE_STORE DKTIDE_BOARD"),
        ("回想十年前的分裂之谜，你更在意哪里？",
         "一点点拼齐城市的时间线|看今天的人怎样记着同一件往事", "p s", "DKTIDE_STORE DKTIDE_CITY"),
        ("说到阿光和影子的关系，你先想起什么？",
         "两边各有理由一路同行|两边看同一份过去时的态度", "r s", "DKTIDE_STORE DKTIDE_FILM"),
    )),
    ("peoplememory", "回忆日常谈话与暗水城人物", (
        ("想起城里的人，你更记得哪一幕？",
         "鱼婶在码头和人说话的样子|阮府里阮太太的反应|小刺头讲起自己家里的事", "o s r", "DKTIDE_STORE DKTIDE_FISH"),
        ("玩一遍后，最想再听谁的说法？",
         "曾经只匆匆见过的一位街坊|和案情直接有关、已经聊过的人", "w p", "DKTIDE_STORE DKTIDE_BOARD"),
        ("想起能在城里打工和钓鱼，你喜欢哪种空档？",
         "做件有收入的短活再查案|留点时间就坐在水边看一会", "k h", "DKTIDE_FISH"),
    )),
    ("end", "结尾后真相、选择和统计", (
        ("看到一条结局后，哪件事更想接着做？",
         "回到选项分叉，看看还能怎样收尾|反看案子里几件当初没弄懂的事", "i p", "DKTIDE_STORE DKTIDE_CITY"),
        ("章节结束出现玩家选择对比。你会先留意什么？",
         "自己的选法和其他人差多少|剧情树上还空着哪些分支", "k c", "DKTIDE_CITY"),
        ("它的几种结局让你最想和人聊什么？",
         "当时为什么替阿光那么选|换个选法后，哪些人物的去向会变", "r s", "DKTIDE_STORE DKTIDE_CITY"),
    )),
]


PACKS = [pack(
    "killtheshadowsteam", "杀死影子", ["steam-2660230"],
    "2026 年 8 月正式发行的 Windows 版，已核第 26155156 号正式更新",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("使用正式版简中剧情事件、角色和常规选择。回溯只观察过去。询问选项限游戏里的谈话、物件、地图、文字与结果。",),
)]
PACKS[0]['sources'] = SOURCES
