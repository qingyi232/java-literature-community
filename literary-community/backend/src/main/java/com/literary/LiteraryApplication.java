package com.literary;

import org.mybatis.spring.annotation.MapperScan;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
@MapperScan("com.literary.mapper")
public class LiteraryApplication {
    public static void main(String[] args) {
        SpringApplication.run(LiteraryApplication.class, args);
    }
}
