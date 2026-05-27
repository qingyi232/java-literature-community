package com.literary.common;

public class Constants {
    // 用户状态
    public static final int USER_STATUS_DISABLED = 0;
    public static final int USER_STATUS_NORMAL = 1;
    
    // 文章状态
    public static final int ARTICLE_STATUS_DRAFT = 0;
    public static final int ARTICLE_STATUS_PUBLISHED = 1;
    public static final int ARTICLE_STATUS_REVIEWING = 2;
    
    // 通知类型
    public static final int NOTIFY_LIKE_ARTICLE = 1;
    public static final int NOTIFY_LIKE_COMMENT = 2;
    public static final int NOTIFY_COMMENT_ARTICLE = 3;
    public static final int NOTIFY_REPLY_COMMENT = 4;
    public static final int NOTIFY_FOLLOW = 5;
    public static final int NOTIFY_COLLECT = 6;
    public static final int NOTIFY_SYSTEM = 7;
    
    // Redis Key前缀
    public static final String REDIS_USER_TOKEN = "user:token:";
    public static final String REDIS_ARTICLE_VIEW = "article:view:";
    public static final String REDIS_ARTICLE_LIKE = "article:like:";
    public static final String REDIS_HOT_ARTICLE = "article:hot";
}
