package com.literary.service.impl;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.literary.common.PageResult;
import com.literary.entity.Category;
import com.literary.mapper.CategoryMapper;
import com.literary.service.CategoryService;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class CategoryServiceImpl extends ServiceImpl<CategoryMapper, Category> implements CategoryService {

    @Override
    public List<Category> getAllCategories() {
        return lambdaQuery()
                .eq(Category::getStatus, 1)
                .orderByAsc(Category::getSortOrder)
                .list();
    }

    @Override
    public PageResult<Category> getPageList(Integer pageNum, Integer size) {
        Page<Category> page = new Page<>(pageNum, size);
        lambdaQuery()
                .orderByAsc(Category::getSortOrder)
                .page(page);
        return PageResult.of(page.getTotal(), page.getPages(), page.getCurrent(), page.getSize(), page.getRecords());
    }

    @Override
    public void addCategory(Category category) {
        if (category.getSortOrder() == null) {
            category.setSortOrder(0);
        }
        if (category.getArticleCount() == null) {
            category.setArticleCount(0);
        }
        if (category.getStatus() == null) {
            category.setStatus(1);
        }
        save(category);
    }

    @Override
    public void updateCategory(Category category) {
        updateById(category);
    }

    @Override
    public void deleteCategory(Long id) {
        removeById(id);
    }
}
