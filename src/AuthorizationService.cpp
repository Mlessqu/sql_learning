#include "AuthorizationService.h++"

#include <iostream>

#include "Encryption.h++"

namespace fela
{
    constexpr std::chrono::minutes SWEEP_SESSIONS_TIME_INTERVAL = std::chrono::minutes{5};


    AuthorizationService::AuthorizationService(DataBase& _data_base) : data_base_(_data_base),
                                                                       last_cleanup_(std::chrono::steady_clock::now())
    {
    }


    bool AuthorizationService::create_account(const std::string& _username, const std::string& _password)
    {
        auto result = data_base_.insert_account(_username, encryption::encrypt_password(_password));
        if (result.status_ == DatabaseStatus::ok)
        {
            return true;
        }
        return false;
    }


    std::optional<std::string> AuthorizationService::session_username(const std::string& _raw_token)
    {
        auto result = validate_token(_raw_token);
        if (!result)
        {
            return std::nullopt;
        }
        DbResult db_result = data_base_.find_username_by_acc_id(*result);
        if (db_result.status_ != DatabaseStatus::ok)
        {
            return std::nullopt;
        }
        return db_result.acc_user_;
    }


    std::optional<int> AuthorizationService::validate_token(const std::string _raw_token) const
    {
        std::string encrypted_token = encryption::encrypt_token(_raw_token);
        DbResult db_result = data_base_.find_session(encrypted_token);
        if (db_result.status_ != DatabaseStatus::ok)
        {
            return std::nullopt;
        }
        return db_result.acc_id_;
    }


    std::optional<std::string> AuthorizationService::log_in(const std::string& _username, const std::string& _password)
    {
        check_for_cleanup();
        DbResult db_result = data_base_.find_account_by_username(_username);
        if (!db_result.acc_id_)
        {
            return std::nullopt;
        }
        int acc_id = *db_result.acc_id_;
        if (!db_result.acc_pass_hash_)
        {
            return std::nullopt;
        }

        if (encryption::verify_password(_password, *db_result.acc_pass_hash_))
        {
            auto created_token = encryption::generate_token();
            std::string encrypted_token = encryption::encrypt_token(created_token);
            auto result = data_base_.create_session(acc_id, encrypted_token);
            return created_token;
        }
        return std::nullopt;
    }


    bool AuthorizationService::log_out(const std::string& _raw_token)
    {
        auto token = validate_token(_raw_token);
        if (!token)
        {
            std::cout << "eh? who are you?";
            return false;
        }
        DbResult result = this->data_base_.delete_session(encryption::encrypt_token(_raw_token));
        if (result.status_ != DatabaseStatus::ok)
        {
            std::cout << "Something went wrong when deleting session";
            return false;
        }
        std::cout << "ok, bye! logged out";
        return true;
    }


    bool AuthorizationService::delete_account(const std::string& _username, const std::string& _raw_token)
    {
        const std::optional<int> acc_id = validate_token(_raw_token);
        if (!acc_id) return false;

        DbResult result = data_base_.delete_account_by_username(_username, *acc_id);
        if (result.status_ != DatabaseStatus::ok)
        {
            std::cerr << "Something went wrong when deleting account\n";
            return false;
        }
        return true;
    }


    void AuthorizationService::check_for_cleanup()
    {
        std::chrono::steady_clock::duration difference = std::chrono::steady_clock::now() - last_cleanup_;
        if (difference >= SWEEP_SESSIONS_TIME_INTERVAL)
        {
            DbResult result = data_base_.delete_expired_sessions();
            if (result.status_ != DatabaseStatus::ok)
            {
                std::cerr << "Something went wrong when deleting sessions\n";
            }
            last_cleanup_ = std::chrono::steady_clock::now();
            std::cout << "Removed expired sessions\n";
        }
    }


    //implementation details here
} // fela
