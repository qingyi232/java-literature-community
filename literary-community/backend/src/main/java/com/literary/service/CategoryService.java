package com.literary.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.literary.common.PageResult;
import com.literary.entity.Category;

import java.util.List;

public interface CategoryService extends IService<Category> {

    List<Category> getAllCategories();

    PageResult<Category> getPageList(Integer page, Integer size);

    void addCategory(Category category);

    void updateCategory(Category category);

    void deleteCategory(Long id);
}
