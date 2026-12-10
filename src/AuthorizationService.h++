#pragma once
#include"DataBase.h++"
#include<chrono>
/*
 * Responsibility: authorization logic, interpretting sql results
 * Talks  to: httpserver, encryption and database
 */

namespace fela
{
    class AuthorizationService
    {
    public:
        AuthorizationService(DataBase& _data_base);
        //acc managemenet
        [[nodiscard]] bool create_account(const std::string& _username, const std::string& _password);
        [[nodiscard]] bool delete_account(const std::string& _username, const std::string& _raw_token);


        //session management
        std::optional<std::string> log_in(const std::string& _username, const std::string& _password);
        [[nodiscard]] bool log_out(const std::string& _raw_token);
        std::optional<std::string> session_username(const std::string& _raw_token);
    private:
        [[nodiscard]] std::optional<int> validate_token(const std::string _raw_token) const;
        void check_for_cleanup();
        DataBase& data_base_;
        std::chrono::steady_clock::time_point last_cleanup_;
    };
} // fela
