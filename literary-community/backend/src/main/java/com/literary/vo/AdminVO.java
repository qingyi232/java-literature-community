package com.literary.vo;

import lombok.Data;

@Data
public class AdminVO {
    private Long id;
    private String username;
    private String nickname;
    private String avatar;
    private Integer role;
}
