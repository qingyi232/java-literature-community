-- 创建数据库
CREATE DATABASE IF NOT EXISTS literary_community DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE literary_community;

-- 先删除已有表
SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS `report`;
DROP TABLE IF EXISTS `category`;
DROP TABLE IF EXISTS `user_sign`;
DROP TABLE IF EXISTS `user_achievement`;
DROP TABLE IF EXISTS `achievement`;
DROP TABLE IF EXISTS `article_draft`;
DROP TABLE IF EXISTS `comment_like`;
DROP TABLE IF EXISTS `notification`;
DROP TABLE IF EXISTS `article_collect`;
DROP TABLE IF EXISTS `article_like`;
DROP TABLE IF EXISTS `user_circle`;
DROP TABLE IF EXISTS `user_follow`;
DROP TABLE IF EXISTS `comment`;
DROP TABLE IF EXISTS `article`;
DROP TABLE IF EXISTS `circle`;
DROP TABLE IF EXISTS `admin`;
DROP TABLE IF EXISTS `user`;
SET FOREIGN_KEY_CHECKS = 1;

-- 用户表
CREATE TABLE `user` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `username` VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名',
    `password` VARCHAR(100) NOT NULL COMMENT '密码',
    `nickname` VARCHAR(50) NOT NULL COMMENT '昵称',
    `avatar` VARCHAR(255) DEFAULT NULL COMMENT '头像',
    `email` VARCHAR(100) DEFAULT NULL COMMENT '邮箱',
    `phone` VARCHAR(20) DEFAULT NULL COMMENT '手机号',
    `gender` VARCHAR(10) DEFAULT NULL COMMENT '性别',
    `bio` VARCHAR(500) DEFAULT NULL COMMENT '个人简介',
    `follow_count` INT DEFAULT 0 COMMENT '关注数',
    `fans_count` INT DEFAULT 0 COMMENT '粉丝数',
    `article_count` INT DEFAULT 0 COMMENT '文章数',
    `like_count` INT DEFAULT 0 COMMENT '获赞数',
    `status` TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-正常',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` TINYINT DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- 圈子表
CREATE TABLE `circle` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `name` VARCHAR(50) NOT NULL COMMENT '圈子名称',
    `description` VARCHAR(500) DEFAULT NULL COMMENT '圈子描述',
    `icon` VARCHAR(255) DEFAULT NULL COMMENT '圈子图标',
    `cover_image` VARCHAR(255) DEFAULT NULL COMMENT '封面图',
    `creator_id` BIGINT NOT NULL COMMENT '创建者ID',
    `member_count` INT DEFAULT 0 COMMENT '成员数',
    `article_count` INT DEFAULT 0 COMMENT '文章数',
    `status` TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-正常',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` TINYINT DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='圈子表';

-- 文章分类表
CREATE TABLE `category` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `name` VARCHAR(50) NOT NULL COMMENT '分类名称',
    `description` VARCHAR(200) DEFAULT NULL COMMENT '分类描述',
    `icon` VARCHAR(50) DEFAULT NULL COMMENT '分类图标',
    `sort_order` INT DEFAULT 0 COMMENT '排序',
    `article_count` INT DEFAULT 0 COMMENT '文章数',
    `status` TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-正常',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='文章分类表';

-- 文章表
CREATE TABLE `article` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL COMMENT '作者ID',
    `circle_id` BIGINT DEFAULT NULL COMMENT '所属圈子',
    `category_id` BIGINT DEFAULT NULL COMMENT '文章分类',
    `title` VARCHAR(200) NOT NULL COMMENT '标题',
    `summary` VARCHAR(500) DEFAULT NULL COMMENT '摘要',
    `content` LONGTEXT NOT NULL COMMENT '内容',
    `cover_image` VARCHAR(255) DEFAULT NULL COMMENT '封面图',
    `tags` VARCHAR(200) DEFAULT NULL COMMENT '标签',
    `view_count` INT DEFAULT 0 COMMENT '浏览量',
    `like_count` INT DEFAULT 0 COMMENT '点赞数',
    `comment_count` INT DEFAULT 0 COMMENT '评论数',
    `collect_count` INT DEFAULT 0 COMMENT '收藏数',
    `status` TINYINT DEFAULT 1 COMMENT '状态：0-草稿 1-已发布 2-审核中',
    `is_top` TINYINT DEFAULT 0 COMMENT '是否置顶',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` TINYINT DEFAULT 0,
    INDEX `idx_user_id` (`user_id`),
    INDEX `idx_circle_id` (`circle_id`),
    INDEX `idx_create_time` (`create_time`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='文章表';

-- 评论表
CREATE TABLE `comment` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `article_id` BIGINT NOT NULL COMMENT '文章ID',
    `user_id` BIGINT NOT NULL COMMENT '评论用户ID',
    `parent_id` BIGINT DEFAULT NULL COMMENT '父评论ID',
    `reply_user_id` BIGINT DEFAULT NULL COMMENT '回复的用户ID',
    `root_id` BIGINT DEFAULT NULL COMMENT '根评论ID',
    `content` TEXT NOT NULL COMMENT '评论内容',
    `like_count` INT DEFAULT 0 COMMENT '点赞数',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `deleted` TINYINT DEFAULT 0,
    INDEX `idx_article_id` (`article_id`),
    INDEX `idx_root_id` (`root_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='评论表';

-- 用户关注表
CREATE TABLE `user_follow` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL COMMENT '关注者',
    `follow_user_id` BIGINT NOT NULL COMMENT '被关注者',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY `uk_user_follow` (`user_id`, `follow_user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户关注表';

-- 用户圈子关联表
CREATE TABLE `user_circle` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL,
    `circle_id` BIGINT NOT NULL,
    `role` TINYINT DEFAULT 0 COMMENT '角色：0-普通成员 1-管理员 2-创建者',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY `uk_user_circle` (`user_id`, `circle_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户圈子关联表';

-- 文章点赞表
CREATE TABLE `article_like` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL,
    `article_id` BIGINT NOT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY `uk_user_article` (`user_id`, `article_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='文章点赞表';

-- 文章收藏表
CREATE TABLE `article_collect` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL,
    `article_id` BIGINT NOT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY `uk_user_article` (`user_id`, `article_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='文章收藏表';

-- 通知表
CREATE TABLE `notification` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL COMMENT '接收通知的用户',
    `sender_id` BIGINT DEFAULT NULL COMMENT '发送者ID',
    `target_id` BIGINT DEFAULT NULL COMMENT '目标ID',
    `type` TINYINT NOT NULL COMMENT '通知类型',
    `content` VARCHAR(500) DEFAULT NULL COMMENT '通知内容',
    `is_read` TINYINT DEFAULT 0 COMMENT '是否已读',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX `idx_user_id` (`user_id`),
    INDEX `idx_is_read` (`is_read`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='通知表';

-- 成就表
CREATE TABLE `achievement` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `name` VARCHAR(50) NOT NULL COMMENT '成就名称',
    `description` VARCHAR(200) DEFAULT NULL COMMENT '成就描述',
    `icon` VARCHAR(255) DEFAULT NULL COMMENT '成就图标',
    `badge` VARCHAR(255) DEFAULT NULL COMMENT '徽章图片',
    `type` TINYINT NOT NULL COMMENT '类型：1-文章数 2-获赞数 3-粉丝数 4-评论数 5-签到天数',
    `threshold` INT NOT NULL COMMENT '达成条件阈值',
    `points` INT DEFAULT 0 COMMENT '成就积分',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='成就表';

-- 用户成就关联表
CREATE TABLE `user_achievement` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL,
    `achievement_id` BIGINT NOT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY `uk_user_achievement` (`user_id`, `achievement_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户成就关联表';

-- 用户签到表
CREATE TABLE `user_sign` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL,
    `sign_date` DATE NOT NULL COMMENT '签到日期',
    `continuous_days` INT DEFAULT 1 COMMENT '连续签到天数',
    `total_days` INT DEFAULT 1 COMMENT '累计签到天数',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY `uk_user_date` (`user_id`, `sign_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户签到表';

-- 评论点赞表
CREATE TABLE `comment_like` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL,
    `comment_id` BIGINT NOT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY `uk_user_comment` (`user_id`, `comment_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='评论点赞表';

-- 文章草稿表
CREATE TABLE `article_draft` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL,
    `article_id` BIGINT DEFAULT NULL COMMENT '关联的文章ID',
    `title` VARCHAR(200) DEFAULT NULL,
    `content` LONGTEXT DEFAULT NULL,
    `summary` VARCHAR(500) DEFAULT NULL,
    `cover_image` VARCHAR(255) DEFAULT NULL,
    `tags` VARCHAR(200) DEFAULT NULL,
    `circle_id` BIGINT DEFAULT NULL,
    `category_id` BIGINT DEFAULT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX `idx_user_id` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='文章草稿表';

-- 管理员表
CREATE TABLE `admin` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `username` VARCHAR(50) NOT NULL UNIQUE,
    `password` VARCHAR(100) NOT NULL,
    `nickname` VARCHAR(50) DEFAULT NULL,
    `avatar` VARCHAR(255) DEFAULT NULL,
    `role` TINYINT DEFAULT 2 COMMENT '1-超级管理员 2-普通管理员',
    `status` TINYINT DEFAULT 1,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='管理员表';

-- 插入默认管理员（密码：admin123）
INSERT INTO `admin` (`username`, `password`, `nickname`, `role`, `status`) VALUES
('admin', '0192023a7bbd73250516f069df18b500', '超级管理员', 1, 1);

-- 插入测试用户（密码：123456）
INSERT INTO `user` (`username`, `password`, `nickname`, `bio`, `article_count`, `fans_count`, `like_count`, `status`) VALUES
('test', 'e10adc3949ba59abbe56e057f20f883e', '清风明月', '喜欢诗词，热爱生活', 5, 128, 256, 1),
('zhangsan', 'e10adc3949ba59abbe56e057f20f883e', '书香门第', '读书破万卷，下笔如有神', 3, 86, 167, 1),
('lisi', 'e10adc3949ba59abbe56e057f20f883e', '茶禅一味', '茶道爱好者，文字记录者', 4, 95, 189, 1),
('wangwu', 'e10adc3949ba59abbe56e057f20f883e', '山中隐士', '采菊东篱下，悠然见南山', 2, 67, 134, 1),
('zhaoliu', 'e10adc3949ba59abbe56e057f20f883e', '琴心剑胆', '古琴爱好者，武侠迷', 3, 78, 145, 1);

-- 插入默认圈子数据
INSERT INTO `circle` (`name`, `description`, `creator_id`, `member_count`, `article_count`) VALUES
('诗歌', '古今中外诗歌创作与鉴赏，感受文字的韵律之美', 2, 128, 2),
('散文', '散文随笔，记录生活点滴，抒发内心情感', 3, 96, 3),
('小说', '小说创作与阅读分享，构建属于自己的故事世界', 4, 156, 3),
('古风', '古风文学创作与欣赏，穿越时空的文字之旅', 5, 85, 2),
('悬疑', '悬疑推理文学交流，烧脑与智慧的碰撞', 2, 67, 2),
('科幻', '科幻文学爱好者聚集地，探索未知的宇宙', 3, 78, 3);

-- 插入默认文章数据
-- 诗歌圈子文章 (circle_id = 1)
INSERT INTO `article` (`user_id`, `circle_id`, `title`, `summary`, `content`, `view_count`, `like_count`, `comment_count`, `collect_count`, `status`) VALUES
(1, 1, '春日偶得', '春风又绿江南岸，明月何时照我还。漫步于江畔，看柳絮纷飞，心中忽有所感...', 
'春风又绿江南岸，明月何时照我还。

漫步于江畔，看柳絮纷飞，心中忽有所感。春天总是这样，带着希望与温暖，悄然而至。

江南的春天，是烟雨朦胧的，是杏花微雨的，是燕子呢喃的。站在古老的石桥上，看着远处的青山，近处的流水，心中涌起一股莫名的感动。

桃花依旧笑春风，人面不知何处去。每当春天来临，总会想起那些逝去的岁月，那些曾经的美好。春天是希望的季节，也是怀念的季节。

这便是文学的力量，让我们在平凡的日子里，发现不平凡的美。', 328, 56, 12, 23, 1),

(2, 1, '读《人间词话》有感', '王国维先生的境界说，道出了诗词创作的真谛。有我之境与无我之境，皆是心灵的映照...', 
'王国维先生的境界说，道出了诗词创作的真谛。

有我之境与无我之境，皆是心灵的映照。读《人间词话》，如饮甘泉，沁人心脾。

"昨夜西风凋碧树，独上高楼，望尽天涯路。"此第一境也。
"衣带渐宽终不悔，为伊消得人憔悴。"此第二境也。
"众里寻他千百度，蓦然回首，那人却在灯火阑珊处。"此第三境也。

王国维先生以三首词概括了人生的三种境界，实在是精妙绝伦。第一境是迷茫与追寻，第二境是执着与坚持，第三境是顿悟与超脱。

人生如词，词如人生。我们每个人都在这三种境界中徘徊，或迷茫，或执着，或顿悟。', 512, 89, 23, 45, 1);

-- 散文圈子文章 (circle_id = 2)
INSERT INTO `article` (`user_id`, `circle_id`, `title`, `summary`, `content`, `view_count`, `like_count`, `comment_count`, `collect_count`, `status`) VALUES
(3, 2, '茶室小记', '一盏清茶，半日闲情。茶烟袅袅中，时光仿佛慢了下来。这便是生活该有的样子...', 
'一盏清茶，半日闲情。

茶烟袅袅中，时光仿佛慢了下来。这便是生活该有的样子。

茶室不大，却布置得雅致。一张老榆木茶桌，几把竹椅，墙上挂着一幅水墨山水。窗外是一丛翠竹，风过时沙沙作响。阳光透过竹叶的缝隙，在地上投下斑驳的光影，随风轻轻摇曳。

泡茶是一种仪式，也是一种修行。看茶叶在水中舒展，闻茶香在空气中弥漫，品茶味在舌尖上回甘。第一泡是苦的，第二泡是甜的，第三泡是淡的。人生不也是如此吗？

茶室的主人是一位年过花甲的老者，须发皆白，却精神矍铄。他说，喝茶不在于茶的好坏，而在于喝茶的心境。心静了，粗茶也是好茶；心乱了，好茶也品不出味道。

我在茶室坐了一个下午，喝了三壶茶，听老者讲了许多故事。离开时，夕阳西下，天边染上了一层金红色。我忽然觉得，这半日的闲情，比什么都珍贵。

人生如茶，苦尽甘来。愿我们都能在忙碌的生活中，找到属于自己的那一盏清茶。', 267, 45, 8, 19, 1),

(4, 2, '山居岁月', '远离尘嚣，择一山居。晨起听鸟鸣，暮看云归处。简单的日子，却有着不简单的宁静...', 
'远离尘嚣，择一山居。

晨起听鸟鸣，暮看云归处。简单的日子，却有着不简单的宁静。

山居的日子是慢的。没有城市的喧嚣，没有工作的压力，只有山风、流水、鸟鸣、花香。时间在这里仿佛失去了意义，日出而作，日落而息，一切都是那么自然。

清晨，被鸟儿的歌声唤醒。推开窗，山间的雾气还未散去，空气中带着泥土和青草的芬芳。远处的山峰若隐若现，像是一幅水墨画。我泡一杯茶，坐在院子里，看着太阳慢慢升起，金色的阳光洒满整个山谷。

白天，我会在山间漫步，采一些野花野草，或者坐在溪边发呆。溪水清澈见底，小鱼在水中游来游去，偶尔有蜻蜓点水，泛起一圈圈涟漪。

傍晚，坐在院子里，看夕阳西下，看云卷云舒。天边的云彩被染成了各种颜色，红的、橙的、紫的，美得让人窒息。夜幕降临，满天繁星，银河横跨天际，这是在城市里永远看不到的景象。

山居的日子，让我重新认识了生活。原来，幸福可以如此简单。', 445, 78, 15, 34, 1),

(1, 2, '故乡的老槐树', '村口的老槐树，承载了几代人的记忆。每次回乡，总要在树下坐一坐，听风讲述那些古老的故事...', 
'村口的老槐树，承载了几代人的记忆。

每次回乡，总要在树下坐一坐，听风讲述那些古老的故事。

老槐树有多少年了，没人说得清。爷爷说，他小时候这棵树就这么大了。树干粗壮，需要三四个人才能合抱，树冠如盖，遮天蔽日。夏天的时候，整个村子的人都喜欢在树下乘凉，老人们摇着蒲扇讲故事，孩子们在树下追逐嬉戏。

我小时候，最喜欢爬到树上去。从树上可以看到整个村子，看到远处的田野，看到更远处的山。那时候觉得，世界就这么大，而我站在世界的中心。

后来，我离开了村子，去了城市。城市里有高楼大厦，有车水马龙，却没有一棵像老槐树这样的树。每当想家的时候，我就会想起那棵老槐树，想起树下的欢声笑语，想起那些无忧无虑的日子。

如今，村子里的年轻人都走了，只剩下一些老人。老槐树还在，只是显得有些孤独。我每次回去，都会在树下坐很久，听风吹过树叶的沙沙声，仿佛在听一首古老的歌。

老槐树，是故乡的守望者，也是我心中永远的牵挂。', 389, 67, 11, 28, 1);

-- 小说圈子文章 (circle_id = 3)
INSERT INTO `article` (`user_id`, `circle_id`, `title`, `summary`, `content`, `view_count`, `like_count`, `comment_count`, `collect_count`, `status`) VALUES
(2, 3, '长安夜雨（第一章）', '大唐开元年间，长安城的一个雨夜，一个神秘的少年出现在朱雀大街上，由此揭开了一段惊心动魄的故事...', 
'大唐开元年间，长安城。

夜雨淅沥，朱雀大街上行人稀少。一个身穿青衫的少年，撑着一把油纸伞，缓缓走在雨中。他的步伐不紧不慢，仿佛这场雨与他无关。

少年名叫李墨，今年十七岁。三天前，他从江南来到长安，为的是寻找失踪多年的父亲。父亲李云是大唐有名的剑客，十年前突然失踪，杳无音讯。

"客官，要住店吗？"一个伙计从路边的客栈里探出头来。

李墨停下脚步，看了看那块写着"悦来客栈"的招牌，点了点头。

客栈里灯火通明，几个客人正在喝酒聊天。李墨找了个角落坐下，要了一壶酒，一碟花生米。

"听说了吗？城西的王员外家昨晚遭了贼，丢了一颗价值连城的夜明珠。"一个胖子压低声音说道。

"何止是夜明珠，听说还死了人呢。"另一个瘦子接话道。

李墨的耳朵动了动，端起酒杯，假装喝酒，实则在仔细听着。

"据说那贼身手了得，来无影去无踪，官府到现在都没有头绪。"

"这长安城，什么时候变得这么不太平了……"

李墨放下酒杯，眼中闪过一丝精光。他有一种预感，这件事，或许与他要找的人有关。

窗外，雨越下越大。

（未完待续）', 856, 134, 45, 67, 1),

(3, 3, '江湖旧事', '江湖上有一个传说，说的是三十年前的一场惊天大战。那一战，改变了整个武林的格局...', 
'江湖上有一个传说，说的是三十年前的一场惊天大战。

那一战，发生在华山之巅。参战的是当时武林中最顶尖的两个人——剑圣叶孤城和刀王萧十一郎。

没有人知道他们为什么要打这一战，也没有人知道这一战的结果。只知道那一夜，华山上剑光刀影，电闪雷鸣，方圆百里的人都能看到那冲天的光芒。

第二天，有人上山去看，只看到满地的碎石和一把断剑。叶孤城和萧十一郎，都不见了踪影。

从那以后，江湖上再也没有人见过这两个人。有人说他们同归于尽了，有人说他们隐居山林了，还有人说他们去了海外仙山。

三十年过去了，江湖上换了一批又一批的人，但这个传说，却一直流传着。

我叫陈平安，是一个普通的镖师。今天，我要讲的故事，就与这个传说有关。

那是一个月黑风高的夜晚，我押着一批货物从洛阳去往长安。走到半路，突然遇到了一伙劫匪。

"此山是我开，此树是我栽，要想从此过，留下买路财！"为首的是一个黑脸大汉，手持一把大刀，看起来凶神恶煞。

我正要拔刀迎战，突然，一道白光闪过，那黑脸大汉的大刀就断成了两截。

"滚。"一个冷冷的声音响起。

我循声望去，只见一个白衣老者站在路边的大树上，手中握着一把剑，剑身上还在滴着血。

那伙劫匪吓得魂飞魄散，转身就跑。

白衣老者跳下树来，看了我一眼，说道："小子，你的刀法不错，可惜还差了点火候。"

我连忙抱拳道谢："多谢前辈救命之恩，敢问前辈尊姓大名？"

老者微微一笑，说道："我叫叶孤城。"

（未完待续）', 1024, 189, 67, 89, 1),

(5, 3, '深夜书店', '城市的角落里，有一家只在深夜营业的书店。来这里的人，都有着不为人知的故事...', 
'城市的角落里，有一家只在深夜营业的书店。

书店没有招牌，只有一盏昏黄的灯，在夜色中显得格外温暖。来这里的人，都有着不为人知的故事。

我是这家书店的老板，名叫林夜。每天晚上十点，我会准时打开店门，然后一直营业到凌晨四点。

今晚的第一位客人，是一个穿着西装的中年男人。他的眼睛里布满了血丝，看起来已经很久没有睡过好觉了。

"有没有关于失眠的书？"他问。

我指了指角落里的一个书架："那边有一些，您可以看看。"

他走过去，随手拿起一本书，翻了几页，又放下了。然后又拿起另一本，还是翻了几页就放下了。

"其实，"我说，"失眠的人，需要的不是书，而是倾诉。"

他愣了一下，然后苦笑道："你说得对。可是，有些话，不知道该对谁说。"

"那就对我说吧。"我给他倒了一杯茶，"在这家书店里，每个人的秘密都是安全的。"

他沉默了很久，然后开始讲述他的故事。

他是一家公司的高管，事业有成，家庭美满。但是三个月前，他发现妻子出轨了。他没有声张，只是默默地承受着这一切。白天，他还是那个雷厉风行的总裁；晚上，他却只能一个人对着天花板发呆。

"我不知道该怎么办，"他说，"离婚？还是装作什么都不知道？"

我没有回答他的问题，只是说："有时候，答案不在别人那里，而在自己心里。"

他又沉默了很久，然后站起身来，说："谢谢你。"

他走出书店的时候，天边已经泛起了鱼肚白。

这就是深夜书店的日常。每个夜晚，都有不同的人来到这里，带着他们的故事，带着他们的困惑。而我，只是一个倾听者。

（未完待续）', 756, 112, 34, 56, 1);

-- 古风圈子文章 (circle_id = 4)
INSERT INTO `article` (`user_id`, `circle_id`, `title`, `summary`, `content`, `view_count`, `like_count`, `comment_count`, `collect_count`, `status`) VALUES
(5, 4, '古琴三章', '高山流水觅知音，琴声悠悠诉衷情。学琴三载，方知其中深意，非技艺可言...', 
'高山流水觅知音，琴声悠悠诉衷情。

学琴三载，方知其中深意，非技艺可言。

古琴，是中国最古老的弹拨乐器之一。它的声音低沉、悠远、空灵，如同来自远古的呼唤。三千年的历史，赋予了它独特的文化内涵和精神气质。

第一章：初识

初见古琴，便被它的气质所吸引。七弦、十三徽，简单的构造，却能发出如此动人的声音。那是一个秋天的下午，我在一家古玩店里，第一次听到了古琴的声音。

店主是一位年过六旬的老者，他坐在店铺的角落里，轻轻拨动琴弦。那声音，像是山间的流水，像是林中的清风，像是月下的独白。我站在那里，听得入了迷。

"想学吗？"老者问我。

我点了点头。

第二章：学习

学琴是一个漫长的过程。从最基本的指法开始，一点一点地练习。勾、挑、抹、剔，每一个动作都要反复练习上千遍，才能做到自然流畅。

老师说，弹琴不是用手弹的，而是用心弹的。手只是工具，心才是源泉。只有心静了，琴声才能静；只有心远了，琴声才能远。

我每天都会练习两个小时，风雨无阻。一年后，我终于能够完整地弹奏一首曲子了。那是《平沙落雁》，一首描写秋天景色的曲子。

第三章：感悟

琴不仅是乐器，更是修身养性的工具。弹琴时，心要静，气要沉，意要远。

三年过去了，我已经能够弹奏十几首曲子了。但我知道，这只是开始。古琴的世界，深不可测，我只是刚刚踏入门槛而已。

老师说，弹琴一辈子，也弹不完古琴的韵味。我相信他的话。因为每一次弹琴，我都能感受到不同的东西。

高山流水觅知音。我还在寻找，寻找那个能够听懂我琴声的人。', 389, 67, 19, 28, 1),

(1, 4, '长安月下', '月出皎兮，佼人僚兮。长安城的月亮，见证了多少悲欢离合，多少爱恨情仇...', 
'月出皎兮，佼人僚兮。

长安城的月亮，见证了多少悲欢离合，多少爱恨情仇。

那是开元盛世的一个夜晚，我站在大明宫的城楼上，看着天上的明月。月光如水，洒满了整个长安城。远处的坊市灯火通明，近处的宫殿金碧辉煌。

"公子，夜深了，该回去了。"身后传来侍女的声音。

我没有回头，只是轻轻地说："再等一会儿。"

我在等一个人。一个约定在月圆之夜相见的人。

她叫玉环，是长安城里最有名的舞姬。我们相识于一场宫廷宴会，她的舞姿惊艳了所有人，也惊艳了我。

从那以后，我们开始偷偷约会。在月下，在花间，在无人知晓的角落里。我们谈诗论词，我们弹琴吹箫，我们许下了永不分离的誓言。

但是，命运总是喜欢捉弄人。

三个月后，皇上看中了她，要纳她为妃。她没有选择的权利，我也没有反抗的能力。

最后一次见面，是在这个城楼上。她穿着一身红色的宫装，美得像是天上的仙女。

"忘了我吧。"她说。

"我做不到。"我说。

她笑了，笑得很凄凉："那就记住我吧。记住今晚的月亮，记住今晚的我。"

然后，她转身离去，再也没有回头。

那是我最后一次见到她。后来，她成了贵妃，成了皇上最宠爱的女人。而我，离开了长安，浪迹天涯。

很多年过去了，我已经老了。但每当月圆之夜，我还是会想起她，想起那个长安城里最美的女子。

月出皎兮，佼人僚兮。长安的月亮，还是那么圆，那么亮。只是，看月亮的人，已经不在了。', 567, 98, 23, 45, 1);

-- 悬疑圈子文章 (circle_id = 5)
INSERT INTO `article` (`user_id`, `circle_id`, `title`, `summary`, `content`, `view_count`, `like_count`, `comment_count`, `collect_count`, `status`) VALUES
(2, 5, '消失的房客', '老旧公寓的302室，住着一个神秘的房客。他从不与人交流，总是深夜才回来。直到有一天，他消失了...', 
'老旧公寓的302室，住着一个神秘的房客。

他从不与人交流，总是深夜才回来。没有人知道他的名字，没有人知道他的职业，甚至没有人见过他的正脸。

我是这栋公寓的管理员，名叫老张。在这里工作了二十年，见过形形色色的房客，但302室的这位，是最奇怪的一个。

他是三个月前搬进来的。那天晚上下着大雨，他穿着一件黑色的风衣，戴着一顶帽子，拖着一个大箱子，敲开了我的门。

"我要租302室。"他的声音很低沉，听不出年龄。

"好的，请出示一下身份证。"我说。

他从口袋里掏出一张身份证，递给我。我看了一眼，名字叫李明，32岁，籍贯不详。照片上的人戴着眼镜，看起来很普通。

"押一付三，一共四千八。"我说。

他从钱包里掏出一沓现金，数了四千八百块，放在桌上。然后拿起钥匙，头也不回地走了。

从那以后，我就很少见到他了。他总是深夜才回来，凌晨就出门。偶尔在走廊里遇到，他也只是低着头，快步走过，从不打招呼。

三个月来，我对他的了解，仅限于此。

直到昨天晚上。

昨天晚上十一点，我正准备睡觉，突然听到302室传来一声巨响。我连忙跑上去，敲了敲门，没有人应。我又敲了几下，还是没有人应。

我有一种不好的预感。

我用备用钥匙打开了门，眼前的景象让我倒吸一口凉气。

房间里一片狼藉，桌子翻倒在地，椅子断成了两截，墙上还有几道深深的划痕。但是，房间里没有人。

302室的房客，消失了。

我报了警。警察来了之后，仔细搜查了整个房间，没有发现任何有价值的线索。那个大箱子还在，但里面是空的。身份证、手机、钱包，什么都没有留下。

"这个人，就像从来没有存在过一样。"警察说。

我站在302室的门口，看着那扇紧闭的门，心里充满了疑问。

他是谁？他从哪里来？他为什么消失？

这些问题，或许永远都不会有答案了。

（未完待续）', 678, 123, 34, 56, 1),

(4, 5, '第十三个乘客', '深夜的末班公交车上，只有十二个乘客。但司机在后视镜里，却看到了第十三个人...', 
'深夜的末班公交车上，只有十二个乘客。

我是这辆公交车的司机，名叫王强。开了十五年的夜班车，什么怪事都见过，但今晚的事，却让我毛骨悚然。

末班车是晚上十一点半从火车站发车，终点站是城郊的一个小镇。全程大约四十分钟，中间会经过一段荒无人烟的山路。

今晚上车的乘客不多，我数了一下，一共十二个人。有几个是加班回家的上班族，有几个是刚下火车的旅客，还有一对情侣和一个老太太。

车子开出火车站，一切正常。乘客们有的在玩手机，有的在打瞌睡，有的在低声交谈。

大约开了二十分钟，车子进入了那段山路。山路两边是茂密的树林，没有路灯，只有车灯照亮前方的道路。

就在这时，我无意中看了一眼后视镜，顿时愣住了。

后视镜里，我清清楚楚地看到，车厢里有十三个人。

我揉了揉眼睛，再看一遍。没错，是十三个人。多出来的那个人，坐在最后一排的角落里，穿着一身白色的衣服，低着头，看不清脸。

我的心跳开始加速。我明明数过的，上车的时候只有十二个人。这第十三个人，是从哪里来的？

我想回头看一眼，但又不敢。我只能紧紧握住方向盘，继续开车。

车子在山路上行驶着，我时不时地看一眼后视镜。那个白衣人一直坐在那里，一动不动，像是一尊雕像。

终于，车子驶出了山路，前方出现了灯光。我长舒一口气，再看后视镜，那个白衣人不见了。

我停下车，回头看了看最后一排。空的，什么都没有。

我数了数车上的乘客，还是十二个人。

"师傅，怎么停车了？"一个乘客问。

"没……没什么。"我说，重新发动了车子。

那一晚，我把所有乘客都安全送到了目的地。但那个第十三个乘客，却成了我心中永远的谜。

他是谁？他从哪里来？他又去了哪里？

我不知道。我只知道，从那以后，我再也不敢开夜班车了。

（完）', 892, 156, 45, 78, 1);

-- 科幻圈子文章 (circle_id = 6)
INSERT INTO `article` (`user_id`, `circle_id`, `title`, `summary`, `content`, `view_count`, `like_count`, `comment_count`, `collect_count`, `status`) VALUES
(3, 6, '最后一个地球人', '2347年，地球已经不适合人类居住。最后一批移民飞船即将离开，而我，选择留下...', 
'2347年，地球已经不适合人类居住。

大气层被严重污染，海平面上升了五十米，全球平均气温超过了五十度。曾经繁华的城市，如今只剩下断壁残垣。

最后一批移民飞船即将离开，目的地是火星殖民地。那里虽然条件艰苦，但至少还能生存。

而我，选择留下。

我叫陈远，今年六十五岁，是一名退休的环境科学家。五十年前，我就开始研究地球环境恶化的问题，但没有人听我的警告。如今，一切都太晚了。

"陈教授，飞船还有最后一个座位，您真的不走吗？"年轻的飞行员问我。

我摇了摇头："这里是我的家，我哪儿也不去。"

飞行员叹了口气，没有再劝。他知道，我的决定是不会改变的。

飞船起飞了，带着最后一批人类，飞向遥远的火星。我站在废墟中，看着那道光芒消失在天际。

从今天起，我就是最后一个地球人了。

我回到了我的实验室。这是一个地下掩体，有独立的空气循环系统和水处理系统，还有足够我生活十年的物资。

我的任务，是记录地球最后的日子。

第一天，我检查了所有的设备，一切正常。

第七天，我在废墟中发现了一株绿色的植物。这是我三年来第一次看到绿色。我小心翼翼地把它移植到实验室里，给它取名叫"希望"。

第三十天，"希望"开花了。那是一朵小小的白花，在灯光下显得格外美丽。我拍了照片，存入了数据库。

第一百天，我收到了火星殖民地的信号。他们说，一切顺利，新的家园正在建设中。我回复说，地球还活着，我也还活着。

第三百六十五天，"希望"结出了种子。我把种子种在了实验室的每一个角落。如果有一天，地球恢复了，这些种子就是新生命的开始。

我不知道自己还能活多久，但我会一直记录下去。因为我相信，总有一天，人类会回来的。

到那时，他们会看到我的记录，会知道地球最后的日子是什么样的。他们会记住这个教训，不会再犯同样的错误。

这是我作为最后一个地球人的使命。

（未完待续）', 934, 167, 56, 89, 1),

(5, 6, '时间旅行者的告白', '我是一个时间旅行者，来自2150年。我来到这个时代，是为了阻止一场即将发生的灾难...', 
'我是一个时间旅行者，来自2150年。

我来到这个时代，是为了阻止一场即将发生的灾难。

在我的时代，时间旅行已经成为现实。但它不是用来旅游或者改变历史的，而是用来修复时间线的。因为我们发现，历史上有一些关键节点，如果被改变，整个人类文明都会崩溃。

我的任务，就是保护这些节点。

这一次，我来到了2024年。根据我们的计算，在这一年的某一天，会发生一件事，这件事将决定人类的未来。

但我不知道具体是什么事，也不知道具体是哪一天。我只知道，它会发生在这座城市里。

我在这里已经待了三个月了。我租了一间小公寓，找了一份普通的工作，过着普通人的生活。每天，我都在观察周围的一切，寻找那个关键的节点。

今天，我遇到了一个女孩。

她叫林小雨，是一个大学生，在咖啡店里打工。她有一双明亮的眼睛，笑起来的时候，会露出两个小酒窝。

"先生，您的咖啡。"她把咖啡放在我面前。

"谢谢。"我说。

她笑了笑，转身去招呼其他客人。

我看着她的背影，心里突然有一种奇怪的感觉。在我的时代，有一个传说，说的是2024年有一个女孩，她做了一件事，改变了整个世界。

难道，就是她？

我决定继续观察她。不是因为任务，而是因为……我好像喜欢上她了。

这是时间旅行者的大忌。我们不能与过去的人产生感情，因为这会影响我们的判断，甚至改变历史。

但我控制不住自己。

每天，我都会去那家咖啡店，点一杯咖啡，坐在角落里，看着她忙碌的身影。有时候，我们会聊几句，聊天气，聊电影，聊一些无关紧要的事情。

我知道，我不应该这样做。但我停不下来。

也许，这就是命运吧。

（未完待续）', 823, 145, 48, 72, 1),

(1, 6, '星际迷航日志', '这是"希望号"星际飞船的第1825天航行日志。我们已经离开地球五年了，目的地还很遥远...', 
'星际飞船"希望号"航行日志
日期：2089年6月15日
航行天数：第1825天

这是我们离开地球的第五年。

五年前，我们带着人类最后的希望，踏上了这段漫长的旅程。目的地是比邻星b，一颗可能适合人类居住的行星。距离地球4.24光年，以我们的速度，需要飞行五十年。

飞船上一共有一千名船员，分成五个批次进行冷冻休眠。每个批次休眠十年，轮流值班。我是第一批值班的船员，负责飞船的日常维护和航行监控。

今天是我值班的最后一天。明天，我就要进入冷冻舱，开始我的十年休眠。等我醒来的时候，我们应该已经飞行了一半的路程。

五年的时间，说长不长，说短不短。我已经习惯了这种生活——每天检查设备，记录数据，然后在观景窗前发呆。

观景窗外是无尽的星空。那些星星，有的近，有的远，有的明亮，有的暗淡。它们已经在那里存在了几十亿年，而我们，只是宇宙中的一粒尘埃。

有时候，我会想念地球。想念蓝色的天空，想念绿色的草地，想念清晨的阳光和傍晚的微风。但我知道，那个地球已经不存在了。

我们离开的时候，地球已经千疮百孔。战争、污染、气候变化，人类用了几百年的时间，把自己的家园毁得面目全非。

"希望号"是人类最后的希望。如果我们成功了，人类文明就能延续下去；如果我们失败了，人类就会彻底灭绝。

这个责任太重了，重得让人喘不过气来。

但我不能放弃。我们都不能放弃。

明天，我就要进入冷冻舱了。在那之前，我想对未来的自己说一句话：

不要忘记我们为什么出发。不要忘记我们肩负的使命。不要忘记，我们是人类最后的希望。

航行日志记录完毕。
船员：张明
职务：首席工程师

（未完待续）', 756, 134, 42, 65, 1);

-- 更新圈子的真实文章数量
SET SQL_SAFE_UPDATES = 0;
UPDATE `circle` c SET `article_count` = (SELECT COUNT(*) FROM `article` a WHERE a.`circle_id` = c.`id` AND a.`status` = 1 AND a.`deleted` = 0);
SET SQL_SAFE_UPDATES = 1;

-- 插入默认成就数据
INSERT INTO `achievement` (`name`, `description`, `type`, `threshold`, `points`) VALUES
('初出茅庐', '发布第1篇文章', 1, 1, 10),
('小有名气', '发布10篇文章', 1, 10, 50),
('著作等身', '发布50篇文章', 1, 50, 200),
('初获认可', '获得10个赞', 2, 10, 20),
('人气作者', '获得100个赞', 2, 100, 100),
('万人迷', '获得1000个赞', 2, 1000, 500),
('小有粉丝', '拥有10个粉丝', 3, 10, 30),
('粉丝百人', '拥有100个粉丝', 3, 100, 150),
('签到达人', '累计签到7天', 5, 7, 20),
('签到狂人', '累计签到30天', 5, 30, 100),
('签到大师', '累计签到100天', 5, 100, 300);

-- 插入默认分类数据
INSERT INTO `category` (`name`, `description`, `icon`, `sort_order`) VALUES
('小说', '长短篇小说创作，构建属于自己的故事世界', 'Reading', 1),
('诗歌', '古今中外诗歌创作与鉴赏，感受文字的韵律之美', 'Sunrise', 2),
('散文', '散文随笔，记录生活点滴，抒发内心情感', 'Document', 3),
('书评', '读书笔记与书籍评论，分享阅读心得', 'Notebook', 4),
('杂文', '时评杂感、议论随笔，观察社会百态', 'ChatDotRound', 5),
('古风', '古风文学创作与欣赏，穿越时空的文字之旅', 'MagicStick', 6),
('科幻', '科幻文学创作，探索未知的宇宙与未来', 'Cpu', 7),
('悬疑', '悬疑推理文学交流，烧脑与智慧的碰撞', 'Search', 8);

-- 举报表
CREATE TABLE `report` (
    `id` BIGINT PRIMARY KEY AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL COMMENT '举报人ID',
    `target_type` TINYINT NOT NULL COMMENT '目标类型：1-文章 2-评论 3-用户',
    `target_id` BIGINT NOT NULL COMMENT '目标ID',
    `reason` VARCHAR(50) NOT NULL COMMENT '举报原因',
    `description` VARCHAR(500) DEFAULT NULL COMMENT '详细描述',
    `status` TINYINT DEFAULT 0 COMMENT '状态：0-待处理 1-已处理 2-已驳回',
    `handle_result` VARCHAR(200) DEFAULT NULL COMMENT '处理结果',
    `handler_id` BIGINT DEFAULT NULL COMMENT '处理人ID',
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX `idx_status` (`status`),
    INDEX `idx_user_id` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='举报表';
