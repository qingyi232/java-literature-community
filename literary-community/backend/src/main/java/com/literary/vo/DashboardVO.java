package com.literary.vo;

import lombok.Data;
import java.util.List;

@Data
public class DashboardVO {
    private Long userCount;
    private Long articleCount;
    private Long commentCount;
    private Long circleCount;
    
    private Long todayUserCount;
    private Long todayArticleCount;
    private Long todayCommentCount;
    
    private List<StatItem> weeklyStats;
    
    @Data
    public static class StatItem {
        private String date;
        private Long userCount;
        private Long articleCount;
    }
}
