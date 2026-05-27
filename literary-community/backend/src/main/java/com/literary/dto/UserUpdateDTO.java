package com.literary.dto;

import lombok.Data;

@Data
public class UserUpdateDTO {
    private String nickname;
    private String avatar;
    private String email;
    private String phone;
    private String gender;
    private String bio;
    private String oldPassword;
    private String newPassword;
}
