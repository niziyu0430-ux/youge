"""《凯恩与林奇2：伏天》Windows 本体专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source('KL2DD_PC', 'Square Enix Steam 简中描述与 Windows 本体',
           'https://store.steampowered.com/app/28000/Kane__Lynch_2_Dog_Days/?l=schinese', 'official_store',
           '独立 2010 Windows 游戏，简中名称“凯恩与林奇2：伏天”、手持影像、单人与合作。'),
    source('KL2DD_IO', 'IO Interactive 本体剧情和合作说明',
           'https://ioi.dk/kane-lynch-2-dog-days', 'official_product',
           '两位主角在上海重逢、塑造不同性格、城区屋顶及单人/合作。'),
    source('KL2DD_CAM', 'IO Interactive 制作人谈手持镜头和现场感',
           'https://www.videogamer.com/previews/kane-and-lynch-2-dog-days-interview/', 'developer',
           '制作人的摄像机选择、低保真网络影像参考与设置目的。'),
    source('KL2DD_PLAY', 'Windows 零售版逐章实玩',
           'https://www.youtube.com/watch?v=6wKA1mO9EII', 'gameplay',
           '开篇上海小街、通讯、饭馆、列车/机场的后续章节与界面。'),
    source('KL2DD_ACT', 'Steam 正式本体章节与模式成绩',
           'https://steamcommunity.com/stats/KaneAndLynch2/achievements', 'official_product',
           'Welcome to Shanghai、The Details、Laying Low 四川饭馆、Out of Shanghai、合作章节与街机回合成就。'),
    source('KL2DD_ARC', 'Steam App 28000 内置街机与合作里程碑',
           'https://steamcommunity.com/achievements/28000', 'official_product',
           '基础版有街机计分及回合、合作章节成就，排除 Doggie Bag 标记。'),
    source('KL2DD_UI', 'Windows 玩家实测稳定镜头和载入界面',
           'https://store.steampowered.com/app/28000/Kane%20%26%20Lynch%202%3A%20Dog%20Days?l=english', 'gameplay',
           'Steadycam 本体选项、仿缓冲加载及配音环境。'),
    source('KL2DD_ZH', 'Game LIFE 的伏天实玩及中文称呼',
           'https://gamelife.tw/gamenews/archive-12231/', 'gameplay',
           '喋血双雄地区译名，镜头开关与欢迎来到上海的游戏内场景。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('arrive', '从上海的第一章选择怎样开始眼前的战役。', (
        ('今晚刚开《欢迎来到上海》。你先自己看林奇开场，还是约朋友一起打这一章？', '现在开，自己看个开头|等朋友来一起玩战役', 's o', 'KL2DD_PC KL2DD_IO KL2DD_PLAY'),
        ('第一章很久没玩了。先开这一章熟悉镜头，还是直接接以前的进度？', '回第一章把眼睛适应一下|接着上回的故事', 't q', 'KL2DD_PLAY KL2DD_UI'),
        ('准备给第一次玩的朋友挑一段，你会开整个故事，还是先让他看一局内置街机？', '从上海街巷的故事开头玩|先开一轮短一点的街机', 's i', 'KL2DD_PC KL2DD_ARC'),
    )),
    ('camera', '用稳定镜头选项处理第一人称式拍摄感和可读性。', (
        ('手持效果跟着林奇走一会儿就晃。你会现在开稳定镜头，还是先体验原样？', '开稳定镜头，把画面看清|先试试原来的手持感', 'f a', 'KL2DD_CAM KL2DD_UI KL2DD_ZH'),
        ('回到上海开场，同一段街巷已经看过。你要换个镜头设置再走一遍吗？', '试另一档镜头，看区别|保留刚才顺手的镜头', 'i h', 'KL2DD_UI KL2DD_ZH KL2DD_PLAY'),
        ('去到列车那段以后，晃动有点看不下去。你先暂停休息，还是切一下选项再走？', '停一会儿再回来|先开稳定镜头把这一段走完', 'h y', 'KL2DD_UI KL2DD_PLAY'),
    )),
    ('sights', '在本篇不同地点选择环境或人物。', (
        ('《欢迎来到上海》的窄巷一下挤满招牌。你先看看墙边，还是跟着两人的对话走？', '停一眼看招牌和墙|跟上两个人说的事', 'a s', 'KL2DD_IO KL2DD_PLAY KL2DD_ZH'),
        ('《Laying Low》进了饭馆，你会留意里面的摆设，还是集中听两个人说话？', '看看四川饭馆里摆了什么|听清两人此时的对话', 'a o', 'KL2DD_ACT KL2DD_PLAY'),
        ('从屋顶看游戏里的上海，先多看两眼灯光，还是顺着镜头过完这段？', '多看一下外头的城市灯光|接着看下一段发生什么', 'w q', 'KL2DD_IO KL2DD_PLAY'),
    )),
    ('sound', '根据本体音画的实际播放决定想关注的细节。', (
        ('读条看着像视频缓冲，还有人物的声音。你会留神听前情，还是等它切回画面？', '听听这段在说谁|让它播完，进场再看', 's f', 'KL2DD_UI KL2DD_PLAY'),
        ('游戏里的窄街杂音很多。你回放这段是为了听环境，还是听清林奇和凯恩？', '留意摊位和街道的背景声|把两个人的对话听一遍', 'a s', 'KL2DD_CAM KL2DD_PLAY'),
        ('再开饭馆一章，你更想看像手持拍到的角度，还是听见街声进了室内后怎么变？', '留意镜头往哪儿晃|留意街声进屋后怎么变', 'f a', 'KL2DD_CAM KL2DD_PLAY KL2DD_ACT'),
    )),
    ('pace', '在明确的章节和难度中安排今天的时间。', (
        ('第一章完了，还剩一小会儿。接《The Details》，还是今晚就停在章节结束？', '接下一章看看出什么事|留下一章到下次整段玩', 'w h', 'KL2DD_ACT KL2DD_PLAY'),
        ('想从上海开场重玩。你用原来的难度看人物，还是改高一档再试？', '用熟悉的难度回看剧情|往上提一级再试一章', 's t', 'KL2DD_ACT KL2DD_PLAY'),
        ('快到《Out of Shanghai》，又想回看四川饭馆。今晚先接哪一段？', '接列车那一段剧情|回头看看熟悉的饭馆', 'q a', 'KL2DD_ACT KL2DD_PLAY'),
    )),
    ('pair', '按两个实际主角与合作经历做偏好选择。', (
        ('林奇等来了凯恩。进第一章后，你先留意林奇的反应，还是看两个人怎么搭话？', '看林奇见老搭档是什么样|留意他俩的来回对话', 'r o', 'KL2DD_IO KL2DD_PLAY'),
        ('对话里两个人互相不信。你想接着看林奇的选择，还是重想凯恩先前的话？', '接着看林奇下一步怎么选|回想凯恩原先怎么想', 'r p', 'KL2DD_IO KL2DD_PLAY'),
        ('朋友愿意陪你重过熟章。你会挑两人第一次碰面的地方，还是选双方已经熟起来的一段？', '挑两人最早重新碰面那段|选记得和搭档配合顺的一段', 's o', 'KL2DD_IO KL2DD_ACT KL2DD_PLAY'),
    )),
    ('arcade', '在游戏内短回合与剧情进度之间分配一局时间。', (
        ('故事刚推进到《The Details》。你先把这一章过了，还是切去街机玩一小轮？', '把刚开始这一章玩完|先去街机玩一轮', 'q i', 'KL2DD_ACT KL2DD_ARC KL2DD_PLAY'),
        ('街机过了几回合。剩下的时间留给再刷新记录，还是回单人的上海故事？', '再试把街机成绩往上提|回去接单人的剧情', 'k s', 'KL2DD_ARC KL2DD_PLAY'),
        ('这周想靠一关找回手感。你选玩熟的《欢迎来到上海》，还是小试一轮街机？', '重开一段很熟的关|去街机换一种玩法', 't i', 'KL2DD_ACT KL2DD_ARC'),
    )),
    ('finish', '从列表上的已完成目标和自己的进度选下一步。', (
        ('《欢迎来到上海》成就刚亮。你先去下一章，还是停一下看自己的记录？', '直接走到下一章|看看第一章已经留下什么记录', 'q c', 'KL2DD_ACT KL2DD_PLAY'),
        ('打完饭馆那章以后，你会留意单人成绩，还是回去看和朋友走过几章？', '看自己留了哪些战役记录|翻翻和朋友完成的章节', 'k o', 'KL2DD_ACT KL2DD_ARC'),
        ('结局后两个入口都在。你会重过没看细的场景，还是试一轮街机的目标？', '回某一章补看环境和对话|试一轮街机看看记录', 's q', 'KL2DD_ACT KL2DD_ARC KL2DD_PLAY'),
    )),
    ('lookback', '回想本篇的画面设计。', (
        ('初到上海时，先记住的是街上的招牌，还是像业余摄像头拍出来的感觉？', '看得见那些挤在一起的招牌|晃晃悠悠的手持画面', 'a f', 'KL2DD_PC KL2DD_CAM KL2DD_PLAY'),
        ('试过稳定镜头以后，你更喜欢看清街景，还是喜欢没开时那种临场感？', '画面稳一点，路上细节更好看|原来晃起来像跟着他们在走', 'f a', 'KL2DD_CAM KL2DD_ZH KL2DD_UI'),
        ('饭馆或屋顶两个场景里，留得更牢的是哪一个？', '饭馆里挤着的几张桌和灯|屋外可以看见的楼和夜色', 'h w', 'KL2DD_ACT KL2DD_IO KL2DD_PLAY'),
    )),
    ('story', '回想角色与表演给自己留下的什么。', (
        ('回想林奇和凯恩重逢，你记得更多的是两人的旧交，还是碰上事后才看出的性格？', '他们以前就相识，这次又走到一起|同一个场面里两人反应差很多', 'o r', 'KL2DD_IO KL2DD_PLAY'),
        ('一路玩到两个人越来越难相信对方。你想起的是这种关系，还是故事接下来往哪拐？', '记得两个人看对方的样子|记得事情怎样继续变糟', 'r s', 'KL2DD_IO KL2DD_PLAY'),
        ('一起打过一段合作战役后，你更记得读到了另一边的视角，还是跟朋友一起玩的节奏？', '看到了搭档的另一边|跟朋友那一段一起打得顺', 'r o', 'KL2DD_IO KL2DD_ARC'),
    )),
    ('soundmemory', '回看声音与影像有辨识度的小细节。', (
        ('记起这一作，最先浮现的是像在缓冲的载入页，还是上海街道里混杂的声音？', '像在等一段老视频加载|街边听上去很杂的环境声', 'f a', 'KL2DD_CAM KL2DD_UI KL2DD_PLAY'),
        ('列车一路到后段，留下的更多是越来越紧的节奏，还是它和第一幕故事接上的感觉？', '记得列车一段变急的节奏|记得故事一路收向同一结尾', 'f s', 'KL2DD_ACT KL2DD_PLAY'),
        ('回到饭馆一章时，你更注意到镜头拍出了什么，还是两个老搭档的话终于听明白？', '原先没看细的镜头和摆设|以前没听明白的对话', 'a p', 'KL2DD_ACT KL2DD_PLAY KL2DD_CAM'),
    )),
    ('reopen', '从本篇真实内容回想重新打开的原因。', (
        ('再开《伏天》，你想回上海街巷看一段，还是把没完的几章走到结尾？', '回开头重新看一次上海街景|把剩下的故事收完', 'w q', 'KL2DD_PC KL2DD_ACT KL2DD_PLAY'),
        ('街机打完一轮时，最吸引你再开的是什么？', '还能把刚才成绩再提高一点|还想试另一回合是什么样', 'k w', 'KL2DD_ARC'),
        ('给朋友讲这游戏，你先讲它怎么拍得像随手录像，还是先讲两个人为什么又凑到一块？', '讲像手持录像的样子|讲两位主角怎么重新走到一起', 'a s', 'KL2DD_CAM KL2DD_IO KL2DD_PLAY'),
    )),
]


PACKS = [pack(
    'kaneandlynchdogdayspc', '凯恩与林奇2：伏天', ['steam-28000'],
    'IO Interactive 2010 Windows 伏天本体，上海战役的镜头、环境、角色和基本模式。',
    [three_situations(index, key, purpose, *variants)
     for index, (key, purpose, variants) in enumerate(SCENES, 1)],
    notes=('只核本体可感知的影像、故事、章节和游戏结果。', '不用 DLC 或多人排行，每处都有单人体验可换。'))]
PACKS[0]['sources'] = SOURCES
