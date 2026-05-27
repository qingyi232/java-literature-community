package com.literary.vo;

import lombok.Data;
import java.time.LocalDateTime;

@Data
public class UserVO {
    private Long id;
    private String username;
    private String nickname;
    private String avatar;
    private String email;
    private String phone;
    private String gender;
    private String bio;
    private Integer followCount;
    private Integer fansCount;
    private Integer articleCount;
    private Integer likeCount;
    private Boolean isFollowed;  // 是否已关注
    private LocalDateTime createTime;
}
